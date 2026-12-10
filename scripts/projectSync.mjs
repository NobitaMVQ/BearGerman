// Keeps the GitHub Project (https://github.com/users/NobitaMVQ/projects/PROJECT_NUMBER) in step with each issue's
// labels and milestone, following the "every new issue" checklist in CLAUDE.md:
//   priority label -> Priority (P0/P1/P2), team label -> Team and assignee, milestone -> Iteration.
// Labels and milestones are the source of truth, so issues created from a phone (or by Claude, which
// cannot reach Projects) end up complete on the board. The mapping lives in .github/project-sync.json.
//
// Run by .github/workflows/project-sync.yml. Locally (needs a token with the `project` and `repo` scopes):
//   PROJECT_TOKEN=... GITHUB_REPOSITORY=NobitaMVQ/BearGerman DRY_RUN=true node scripts/projectSync.mjs
// With no issue event it syncs every open issue. DRY_RUN=true only reports what it would change.

import { appendFileSync, readFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

const norm = (s) =>
  String(s ?? '')
    .trim()
    .toLowerCase();
const unique = (xs) => [...new Set(xs)];
/** A milestone title without a trailing "(dates)" part, normalised for comparing. */
const milestoneName = (s) => norm(String(s ?? '').replace(/\s*\([^)]*\)\s*$/, ''));

/** The keys of `table` that appear in `labels` (case-insensitive), in the table's order. */
function matching(table, labels) {
  const have = new Set(labels.map(norm));
  return Object.keys(table).filter((key) => have.has(norm(key)));
}

/**
 * Decides what to change for one issue. Pure: no network, so it is unit-tested.
 * @param {{ labels: string[], milestone: string | null, assignees: string[],
 *           current: Record<string, string | null> }} issue  current: field name -> option or iteration title
 * @param {Record<string, { id: string, name: string, options: { id: string, name: string }[] }>} fields
 *        project fields by lower-case name (iterations are listed as options)
 * @param {any} config the parsed .github/project-sync.json
 */
export function planSync(issue, fields, config) {
  /** @type {{ field: string, fieldId: string, from: string | null, to: string | null, optionId: string | null }[]} */
  const changes = [];
  /** @type {string[]} */
  const warnings = [];

  // Sets (or with `to` null, clears) a field, if it exists and the value differs from today's.
  const want = (fieldName, to) => {
    const field = fields[norm(fieldName)];
    if (!field) {
      warnings.push(`the Project has no field "${fieldName}"`);
      return;
    }
    const from = issue.current[field.name] ?? null;
    if (norm(from) === norm(to)) return;
    if (to === null) {
      changes.push({ field: field.name, fieldId: field.id, from, to: null, optionId: null });
      return;
    }
    const option = field.options.find((o) => norm(o.name) === norm(to));
    if (!option) {
      const names = field.options.map((o) => o.name).join(', ');
      warnings.push(`${field.name} has no option "${to}" (it has: ${names || 'none'})`);
      return;
    }
    changes.push({ field: field.name, fieldId: field.id, from, to: option.name, optionId: option.id });
  };

  // Priority: exactly one priority label.
  const priorities = matching(config.priority.labels, issue.labels);
  if (priorities.length === 1) want(config.priority.field, config.priority.labels[priorities[0]]);
  else if (priorities.length === 0) warnings.push('no priority label');
  else
    warnings.push(
      `more than one priority label (${priorities.join(', ')}); left ${config.priority.field} as it is`,
    );

  // Team: one label sets the field. With two (a shared issue), the field keeps its value if it is one of
  // them; otherwise a person picks the main team on the board.
  const teams = matching(config.team.labels, issue.labels);
  const teamValues = teams.map((t) => config.team.labels[t]);
  const currentTeam = issue.current[fields[norm(config.team.field)]?.name ?? config.team.field] ?? null;
  if (teams.length === 1) want(config.team.field, teamValues[0]);
  else if (teams.length === 0) warnings.push('no team label');
  else if (!teamValues.some((v) => norm(v) === norm(currentTeam)))
    warnings.push(`two team labels (${teams.join(', ')}); pick the main team on the board`);

  // Assignees follow the team labels. Only the people in the mapping are added or removed; anyone else
  // assigned by hand stays.
  /** @type {string[]} */
  let addAssignees = [];
  /** @type {string[]} */
  let removeAssignees = [];
  if (teams.length > 0) {
    const wanted = unique(teams.map((t) => config.team.assignees[t]).filter(Boolean));
    const managed = new Set(Object.values(config.team.assignees).map(norm));
    const have = issue.assignees.map(norm);
    addAssignees = wanted.filter((login) => !have.includes(norm(login)));
    removeAssignees = issue.assignees.filter(
      (login) => managed.has(norm(login)) && !wanted.some((w) => norm(w) === norm(login)),
    );
  }

  // Iteration from the milestone. No milestone (epics) or "After launch" means no iteration.
  // Milestone titles carry their dates ("Iteration 1 (27 Oct - 9 Nov)"), so the part in brackets
  // is ignored: the dates can change without touching the mapping.
  const milestones = config.iteration.milestones;
  const name = milestoneName(issue.milestone);
  const key = Object.keys(milestones).find((m) => milestoneName(m) === name);
  const clears = (config.iteration.clearFor ?? []).map(milestoneName);
  if (key) want(config.iteration.field, milestones[key]);
  else if (issue.milestone === null || clears.includes(name)) want(config.iteration.field, null);
  else warnings.push(`milestone "${issue.milestone}" has no iteration in .github/project-sync.json`);

  return { changes, addAssignees, removeAssignees, warnings };
}

/** One line for the job summary. */
export function describe(number, plan) {
  const parts = plan.changes.map((c) => (c.to === null ? `${c.field} cleared` : `${c.field} → ${c.to}`));
  parts.push(...plan.addAssignees.map((a) => `+@${a}`), ...plan.removeAssignees.map((a) => `−@${a}`));
  const warn = plan.warnings.map((w) => `⚠️ ${w}`);
  return `#${number}: ${[...parts, ...warn].join('; ') || 'up to date'}`;
}

// ---------------------------------------------------------------- GitHub API

const API = 'https://api.github.com';

async function request(token, method, path, body) {
  const res = await fetch(`${API}${path}`, {
    method,
    headers: {
      authorization: `Bearer ${token}`,
      accept: 'application/vnd.github+json',
      'content-type': 'application/json',
      'user-agent': 'gangway-project-sync',
    },
    body: body === undefined ? undefined : JSON.stringify(body),
  });
  const json = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(`${method} ${path}: ${res.status} ${json.message ?? ''}`);
  return json;
}

async function graphql(token, query, variables) {
  const json = await request(token, 'POST', '/graphql', { query, variables });
  if (json.errors) throw new Error(json.errors.map((e) => e.message).join('; '));
  return json.data;
}

const PROJECT_QUERY = `query($owner: String!, $number: Int!) {
  repositoryOwner(login: $owner) { ... on ProjectV2Owner { projectV2(number: $number) {
    id title
    fields(first: 50) { nodes {
      ... on ProjectV2FieldCommon { id name }
      ... on ProjectV2SingleSelectField { options { id name } }
      ... on ProjectV2IterationField { configuration {
        iterations { id title } completedIterations { id title } } }
    } }
  } } }
}`;

const ISSUE_QUERY = `query($owner: String!, $repo: String!, $number: Int!) {
  repository(owner: $owner, name: $repo) { issue(number: $number) {
    id number title
    labels(first: 50) { nodes { name } }
    milestone { title }
    assignees(first: 20) { nodes { login } }
    projectItems(first: 20) { nodes {
      id project { id }
      fieldValues(first: 50) { nodes {
        ... on ProjectV2ItemFieldSingleSelectValue { name field { ... on ProjectV2FieldCommon { name } } }
        ... on ProjectV2ItemFieldIterationValue { title field { ... on ProjectV2FieldCommon { name } } }
      } }
    } }
  } }
}`;

const OPEN_ISSUES_QUERY = `query($owner: String!, $repo: String!, $after: String) {
  repository(owner: $owner, name: $repo) {
    issues(states: OPEN, first: 100, after: $after) { pageInfo { hasNextPage endCursor } nodes { number } }
  }
}`;

async function loadProject(token, owner, number) {
  const data = await graphql(token, PROJECT_QUERY, { owner, number });
  const project = data.repositoryOwner?.projectV2;
  if (!project) throw new Error(`project ${owner}/${number} not found (check the token's project scope)`);
  const fields = {};
  for (const f of project.fields.nodes) {
    if (!f?.id) continue;
    const iterations = f.configuration
      ? [...f.configuration.iterations, ...f.configuration.completedIterations].map((i) => ({
          id: i.id,
          name: i.title,
        }))
      : [];
    fields[norm(f.name)] = {
      id: f.id,
      name: f.name,
      iteration: !!f.configuration,
      options: f.options ?? iterations,
    };
  }
  return { id: project.id, title: project.title, fields };
}

async function openIssueNumbers(token, owner, repo) {
  const numbers = [];
  let after = null;
  for (;;) {
    const data = await graphql(token, OPEN_ISSUES_QUERY, { owner, repo, after });
    const page = data.repository.issues;
    numbers.push(...page.nodes.map((n) => n.number));
    if (!page.pageInfo.hasNextPage) return numbers;
    after = page.pageInfo.endCursor;
  }
}

async function syncIssue(token, owner, repo, project, config, number, dryRun) {
  const data = await graphql(token, ISSUE_QUERY, { owner, repo, number });
  const issue = data.repository.issue;
  let item = issue.projectItems.nodes.find((i) => i.project.id === project.id);
  const current = {};
  for (const v of item?.fieldValues.nodes ?? []) {
    if (v?.field?.name) current[v.field.name] = v.name ?? v.title ?? null;
  }
  const plan = planSync(
    {
      labels: issue.labels.nodes.map((l) => l.name),
      milestone: issue.milestone?.title ?? null,
      assignees: issue.assignees.nodes.map((a) => a.login),
      current,
    },
    project.fields,
    config,
  );
  const added = !item;
  if (dryRun) return { plan, added };

  if (!item) {
    const result = await graphql(
      token,
      `
        mutation ($p: ID!, $c: ID!) {
          addProjectV2ItemById(input: { projectId: $p, contentId: $c }) {
            item {
              id
            }
          }
        }
      `,
      { p: project.id, c: issue.id },
    );
    item = result.addProjectV2ItemById.item;
  }
  for (const c of plan.changes) {
    const iteration = project.fields[norm(c.field)]?.iteration;
    if (c.optionId === null) {
      await graphql(
        token,
        `
          mutation ($p: ID!, $i: ID!, $f: ID!) {
            clearProjectV2ItemFieldValue(input: { projectId: $p, itemId: $i, fieldId: $f }) {
              clientMutationId
            }
          }
        `,
        { p: project.id, i: item.id, f: c.fieldId },
      );
    } else {
      const value = iteration ? { iterationId: c.optionId } : { singleSelectOptionId: c.optionId };
      await graphql(
        token,
        `
          mutation ($p: ID!, $i: ID!, $f: ID!, $v: ProjectV2FieldValue!) {
            updateProjectV2ItemFieldValue(input: { projectId: $p, itemId: $i, fieldId: $f, value: $v }) {
              clientMutationId
            }
          }
        `,
        { p: project.id, i: item.id, f: c.fieldId, v: value },
      );
    }
  }
  const path = `/repos/${owner}/${repo}/issues/${number}/assignees`;
  if (plan.addAssignees.length) await request(token, 'POST', path, { assignees: plan.addAssignees });
  if (plan.removeAssignees.length) await request(token, 'DELETE', path, { assignees: plan.removeAssignees });
  return { plan, added };
}

async function main() {
  const token = process.env.PROJECT_TOKEN;
  if (!token)
    throw new Error('PROJECT_TOKEN is not set (add it under Settings → Secrets and variables → Actions)');
  const [owner, repo] = (process.env.GITHUB_REPOSITORY ?? '').split('/');
  const dryRun = process.env.DRY_RUN === 'true';
  const config = JSON.parse(readFileSync(new URL('../.github/project-sync.json', import.meta.url), 'utf8'));
  const event = process.env.GITHUB_EVENT_PATH
    ? JSON.parse(readFileSync(process.env.GITHUB_EVENT_PATH, 'utf8'))
    : {};

  const project = await loadProject(token, config.project.owner, config.project.number);
  const numbers = event.issue ? [event.issue.number] : await openIssueNumbers(token, owner, repo);

  const lines = [`### Project sync${dryRun ? ' (dry run, nothing changed)' : ''}: ${project.title}`, ''];
  let failed = 0;
  for (const number of numbers) {
    try {
      const { plan, added } = await syncIssue(token, owner, repo, project, config, number, dryRun);
      const note = added ? (dryRun ? '(would be added to the Project) ' : '(added to the Project) ') : '';
      lines.push(`- ${note}${describe(number, plan)}`);
    } catch (err) {
      failed++;
      lines.push(`- #${number}: ❌ ${err.message}`);
    }
  }
  const text = lines.join('\n');
  console.log(text);
  if (process.env.GITHUB_STEP_SUMMARY) appendFileSync(process.env.GITHUB_STEP_SUMMARY, `${text}\n`);
  if (failed) process.exitCode = 1;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  main().catch((err) => {
    console.error(err.message);
    process.exitCode = 1;
  });
}
