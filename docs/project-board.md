# Project board and PR workflow

The same system as Gangway: every change has an issue, every issue has a branch and a pull request, and the
GitHub Project shows the whole backlog.

## The flow

1. **Issue first.** `<PRE>-<n>: title` from the issue form, with type, priority, team labels and an iteration
   milestone (`CLAUDE.md`, "Every new issue").
2. **Branch** `<type>/<pre>-<n>-<slug>` from `master`.
3. **Pull request** titled `<PRE>-<n>: ...`, body `Fixes #n`, filled from the PR template.
4. **CI** (`check`) must be green: formatting, content validation, browser smoke test.
5. **Merge** by the owner. `master` deploys.

`master` must have a branch-protection rule so that changes only arrive through a PR whose `check` job passed (set it
up in step 1 below; the automation Claude runs in cannot change repository settings).

## One-time setup the owner does in the GitHub web UI

GitHub Projects cannot be created from the automation Claude has here, so these steps are yours (5 minutes):

1. **Protect `master`**: repository Settings, Branches (or Rules, Rulesets), Add rule for `master`: _Require a pull
   request before merging_ (0 approvals is fine for a solo owner), _Require status checks to pass_ with the check
   `check` (it appears after the first PR has run CI), _Do not allow bypassing_ (include administrators), block
   force pushes and deletions.
2. **Create the Project**: github.com/NobitaMVQ, Projects, New project, **Board**, name it `Bear German`.
3. Add the fields: `Priority` (single select: `P0`, `P1`, `P2`), `Team` (single select: `Product & Engineering`,
   `Content`), `Iteration` (single select: `Iteration 1`, `Iteration 2`, `Iteration 3`; an _iteration_ field type
   also works).
4. In the Project's **Workflows**, enable "Auto-add to project" for `NobitaMVQ/BearGerman` and "Item closed" to move
   cards to Done.
5. Put the Project's number (the digits in its URL) into `.github/project-sync.json` (`project.number`).
6. Create a classic personal access token with the `project` and `repo` scopes and save it as the repository secret
   `PROJECT_TOKEN`; set the repository **variable** `PROJECT_SYNC` to `on`. The `Project sync` workflow then fills
   Priority, Team, Iteration and the assignee from each issue's labels and milestone, nightly and on every change
   (`scripts/projectSync.mjs`). Run it once by hand from Actions, Run workflow, with "dry run" on, to see what it would
   change.
7. Optional: for `@claude` on issues and PRs, install the Claude GitHub App on the repo and add the secret
   `CLAUDE_CODE_OAUTH_TOKEN` (`.github/workflows/claude.yml`).
8. Optional: Cloudflare, Workers & Pages, import the repo, so each PR gets a preview link and `master` deploys
   (`docs/web-app.md`, Phase 0).

## Labels

Type: `bug`, `enhancement`, `documentation`, `content`, `refactor`, `tests`, `automation`.
Priority: `priority: high` (blocks learners or a release), `priority: medium`, `priority: low`.
Team: `team: Product & Engineering`, `team: Content`.
Prefixes: `CNT` content, `APP` features, `EXM` mock test, `AIX` Claude features, `GRM` grammar, `WEB` web platform,
`TST` tests, `AUT` automation, `DOC` docs.
