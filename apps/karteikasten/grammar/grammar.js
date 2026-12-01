/* Grammar tab: toggles, level filter, search, deep links, mini drills. Exposes grOpen(topicId), grPractise(topicId) and the gap-tag map used by the mock test. */
const GR={lv:'all',q:'',pending:null,pendingDrill:null};
const GR_TAG={
  'art-case':['def-art','Articles and case endings'],'adj-ending':['adj-mixed','Adjective endings'],'pers-pron':['personal','Personal pronouns'],
  'reflexive':['reflexive-verbs','Reflexive pronouns and verbs'],'rel-pron':['rel-ext','Relative pronouns and clauses'],'prep':['prep-dat','Prepositions and case'],
  'da-compound':['verb-prep','Verbs with prepositions and da-/wo- compounds'],'conj':['connectors','Conjunctions and connectors'],'conj-pair':['conj-pairs','Two-part conjunctions'],
  'wenn-als':['wenn-als-ob','wenn / als / wann / da'],'modal':['modal','Modal verbs'],'konj2':['konjunktiv','Konjunktiv II'],'aux':['passiv-ext','Perfekt, Passiv and auxiliary verbs'],
  'verb-form':['perfekt','Verb forms and tenses'],'question-word':['questions','Question words'],'comparison':['komparativ','Comparison'],'negation':['negation','Negation'],
  'noun-form':['nouns-plural','Plural and noun forms'],'vocab':[null,'Vocabulary and meaning']
};
const GR_STORE='telc-drill-v1';
const grRoot=()=>document.getElementById('grRoot');
const grEsc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function grSecs(){return[...grRoot().querySelectorAll('.g-sec')]}
function grOpenSec(s,open){
  const b=s.querySelector('.g-sb2'),h=s.querySelector('.g-sh');
  b.classList.toggle('g-hide',!open);s.classList.toggle('g-open',open);if(h)h.setAttribute('aria-expanded',String(open));
}
function grApply(){
  const R=grRoot();if(!R)return;let shown=0;
  grSecs().forEach(s=>{
    const ok=(GR.lv==='all'||s.dataset.lv===GR.lv)&&(!GR.q||s.textContent.toLowerCase().includes(GR.q));
    s.classList.toggle('g-off',!ok);if(ok){shown++;if(GR.q)grOpenSec(s,true)}
  });
  R.querySelectorAll('.g-layer').forEach(l=>l.classList.toggle('g-off',!l.querySelector('.g-sec:not(.g-off)')));
  const c=document.getElementById('grCount');if(c)c.textContent=shown+' topic'+(shown===1?'':'s')+(GR.q||GR.lv!=='all'?' shown':'');
  R.querySelectorAll('[data-gr=lv]').forEach(b=>b.classList.toggle('on',b.dataset.v===GR.lv));
}
function grGo(id){
  const R=grRoot();if(!R)return;
  GR.lv='all';GR.q='';const q=document.getElementById('grQ');if(q)q.value='';grApply();
  const el=document.getElementById('g-'+id);if(!el)return;
  if(el.classList.contains('g-sec')){grOpenSec(el,true);el.classList.add('g-flash');setTimeout(()=>el.classList.remove('g-flash'),1800)}
  else if(el.classList.contains('g-layer'))el.querySelectorAll('.g-sec').forEach(x=>grOpenSec(x,true));
  el.scrollIntoView({behavior:'smooth',block:'start'});
}
function grFlush(){
  if(GR.pending){const id=GR.pending;GR.pending=null;setTimeout(()=>{grGo(id);if(GR.pendingDrill){const d=GR.pendingDrill;GR.pendingDrill=null;grDrillStart(d)}},60)}
}
function grOpen(id){GR.pending=id;if(location.hash==='#grammar')grFlush();else location.hash='grammar'}
function grPractise(id){GR.pendingDrill=id;grOpen(id)}
function renderGrammar(){grApply();grScores();grFlush()}

/* ---------- mini drills ---------- */
let GR_RUN=null;
function grState(){return GR_RUN}
function grLoad(){try{return JSON.parse(localStorage.getItem(GR_STORE)||'{}')}catch(e){return{}}}
function grSave(o){try{localStorage.setItem(GR_STORE,JSON.stringify(o))}catch(e){}}
function grShuffle(a){const r=a.slice();for(let i=r.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[r[i],r[j]]=[r[j],r[i]]}return r}
function grPanel(id){return id==='mix'?document.getElementById('grMix'):grRoot().querySelector('.g-dpanel[data-d="'+id+'"]')}
function grScores(){
  const st=grLoad();
  grRoot().querySelectorAll('.g-dscore').forEach(e=>{const r=st[e.dataset.d];e.textContent=r?`Last ${r.last}/${r.of} · best ${r.best}/${r.of} · ${r.n}×`:''});
}
function grDrillStart(id){
  const d=id==='mix'?null:GR_DRILLS[id];if(id!=='mix'&&!d)return;
  let items;
  if(id==='mix'){const all=[];Object.entries(GR_DRILLS).forEach(([k,v])=>v.items.forEach(it=>all.push(Object.assign({k},it))));items=grShuffle(all).slice(0,10)}
  else items=grShuffle(d.items.map(it=>Object.assign({k:id},it)));
  items=items.map(it=>{const ix=grShuffle([0,1,2]);return Object.assign({},it,{o:ix.map(i=>it.o[i]),a:ix.indexOf(it.a)})});
  grRoot().querySelectorAll('.g-dpanel').forEach(p=>{p.hidden=true;p.innerHTML=''});
  GR_RUN={id,items,i:0,ok:0,miss:[],picked:null};
  const p=grPanel(id);if(!p)return;p.hidden=false;grDrillRender();
  const sec=p.closest('.g-sec');if(sec)grOpenSec(sec,true);
  p.scrollIntoView({behavior:'smooth',block:'nearest'});
}
function grTopicName(id){const el=document.querySelector('#g-'+id+' .g-sh-title');if(!el)return GR_DRILLS[id]?GR_DRILLS[id].title:id;const c=el.cloneNode(true);c.querySelectorAll('.g-badge').forEach(b=>b.remove());return c.textContent.trim()}
const grTitle=id=>id==='mix'?'Quick mix':GR_DRILLS[id].title;
const grFill=(t,a)=>grEsc(t).replace('___','<b class="g-fill">'+grEsc(a)+'</b>');
function grDrillRender(){
  const R=GR_RUN;if(!R)return;const p=grPanel(R.id);if(!p)return;
  if(R.i>=R.items.length){
    const n=R.items.length;
    if(R.id!=='mix'){const st=grLoad(),o=st[R.id]||{best:0,n:0};st[R.id]={last:R.ok,best:Math.max(o.best||0,R.ok),of:n,n:(o.n||0)+1,ts:Date.now()};grSave(st);grScores()}
    p.innerHTML=`<div class="g-dhead"><b>${grEsc(grTitle(R.id))}</b><span>Result</span></div><p class="g-dres"><b>${R.ok} / ${n}</b> correct${R.ok===n?' — perfect.':''}</p>`
      +(R.miss.length?`<p class="g-dsub">Review these:</p><ul class="g-dmiss">${R.miss.map(it=>`<li><span lang="de">${grFill(it.t,it.o[it.a])}</span><small>${grEsc(it.e)}</small>${(R.id==='mix'||(it.l&&it.l!==R.id))?`<a data-gr="go" data-t="${it.l||it.k}" class="g-dlink">Open topic: ${grEsc(grTopicName(it.l||it.k))}</a>`:''}</li>`).join('')}</ul>`:'')
      +`<div class="g-dacts"><button type="button" class="g-dbtn" data-gr="${R.id==='mix'?'mix':'drill'}" data-t="${R.id}">${R.id==='mix'?'New mix':'Practise again'}</button><button type="button" data-gr="dclose">Close</button></div>`;
    return;
  }
  const it=R.items[R.i];
  p.innerHTML=`<div class="g-dhead"><b>${grEsc(grTitle(R.id))}</b><span>${R.i+1} / ${R.items.length}</span></div>`
    +`<p class="g-dq" lang="de">${grEsc(it.t).replace('___','<span class="g-gap">_____</span>')}</p>`
    +`<div class="g-dopts" role="group" aria-label="Choose the answer">${it.o.map((o,k)=>`<button type="button" data-gr="dpick" data-k="${k}">${grEsc(o)}</button>`).join('')}</div><div class="g-dfb" aria-live="polite"></div>`;
}
function grPick(k){
  const R=GR_RUN;if(!R||R.picked!==null)return;const p=grPanel(R.id),it=R.items[R.i];R.picked=k;
  const right=k===it.a;if(right)R.ok++;else R.miss.push(it);
  p.querySelectorAll('.g-dopts button').forEach((b,i)=>{b.disabled=true;if(i===it.a)b.classList.add('g-right');else if(i===k)b.classList.add('g-wrong')});
  p.querySelector('.g-dfb').innerHTML=`<p class="${right?'g-yes':'g-no'}"><b>${right?'Correct.':'Not quite.'}</b> ${right?'':`The answer is <b lang="de">${grEsc(it.o[it.a])}</b>. `}${grEsc(it.e)}</p><button type="button" class="g-dbtn" data-gr="dnext">${R.i+1>=R.items.length?'See result':'Next'}</button>`;
  const nb=p.querySelector('[data-gr=dnext]');if(nb)nb.focus({preventScroll:true});
}

/* ---------- gender trainer: real nouns from the Wortschatz list, with the clue that predicts the article ---------- */
const GG_STORE='telc-gender-v1';
const GG_MEANING=[
  [/^(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag|Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember|Frühling|Sommer|Herbst|Winter|Morgen|Mittag|Abend|Norden|Süden|Osten|Westen)$/,'der','days, months, seasons, parts of the day, directions','sure'],
  [/^(Gold|Silber|Eisen|Kupfer|Zink|Blei|Zinn|Aluminium)$/,'das','metals','sure']
];
const GG_RULES=[ // [ending, article, label, strength (sure / tendency / weak), nouns where the ending does not mean what it usually means]
  [/(chen|lein)$/i,'das','-chen / -lein','sure',/(kuchen|drachen|rachen|rechen|sachen)$/i],[/(heit|keit)$/i,'die','-heit / -keit','sure'],[/schaft$/i,'die','-schaft','sure'],[/ung$/i,'die','-ung','sure'],
  [/tät$/i,'die','-tät','sure'],[/ion$/i,'die','-ion','sure'],[/(or|eur)$/i,'der','-or / -eur','sure'],[/ik$/i,'die','-ik','sure',/streik$/i],[/ur$/i,'die','-ur','sure'],[/ie$/i,'die','-ie','sure'],
  [/ei$/i,'die','-ei','sure',/(^ei|schrei|osterei|papagei|brei)$/i],[/(enz|anz)$/i,'die','-enz / -anz','sure'],[/(erin|istin|entin|antin|freundin|köchin)$/i,'die','-in (female person)','sure'],
  [/ling$/i,'der','-ling','sure'],[/ismus$/i,'der','-ismus','sure'],[/ment$/i,'das','-ment','sure'],[/tum$/i,'das','-tum','sure'],[/um$/i,'das','-um','sure',/aum$/i],
  [/(ig|ich)$/i,'der','-ig / -ich','sure'],[/o$/i,'das','-o','tendency',/(zoo|tango|mango|nato|euro)$/i],[/ma$/i,'das','-ma','tendency',/(firma|mama|oma)$/i],
  [/(ist|ant|ent)$/i,'der','-ist / -ant / -ent','weak'],[/^Ge.{3,}/,'das','Ge-','weak'],
  [/e$/i,'die','-e','tendency'],[/(er|el)$/i,'der','-er / -el','weak'],[/en$/i,'der','-en','weak']
];
function ggRuleFor(word){
  for(const r of GG_MEANING)if(r[0].test(word))return{art:r[1],label:r[2],strength:r[3]};
  for(const r of GG_RULES)if(r[0].test(word)&&!(r[4]&&r[4].test(word)))return{art:r[1],label:r[2],strength:r[3]};
  return null;
}
function ggPool(lv){return V.filter(v=>gender(v)&&!v.w.includes('/')&&(lv==='ALL'||v.lv===lv))}
function ggLoad(){try{const o=JSON.parse(localStorage.getItem(GG_STORE)||'{}');return{words:o.words||{},rules:o.rules||{},rounds:o.rounds||0}}catch(e){return{words:{},rules:{},rounds:0}}}
function ggSave(o){try{localStorage.setItem(GG_STORE,JSON.stringify(o))}catch(e){}}
let GG=null;
const ggPanel=()=>document.getElementById('grGen');
function ggOpen(){
  const p=ggPanel();if(!p)return;
  grRoot().querySelectorAll('.g-dpanel').forEach(x=>{if(x!==p){x.hidden=true;x.innerHTML=''}});GR_RUN=null;
  const lvs=(typeof lvList==='function'?lvList():['A1','A2','B1']);
  if(!V.length){p.innerHTML='<div class="g-dhead"><b>Gender trainer</b></div><p>The word list is still loading. Try again in a moment.</p>';p.hidden=false;return}
  const cur=GG&&GG.lv||(S.s.level==='ALL'?'ALL':S.s.level),st=ggLoad();
  const rows=Object.entries(st.rules).filter(([k,v])=>v[1]>=3).sort((a,b)=>a[1][0]/a[1][1]-b[1][0]/b[1][1]).slice(0,8);
  p.innerHTML=`<div class="g-dhead"><b>Gender trainer</b><span>${st.rounds} round${st.rounds===1?'':'s'} done</span></div>`
    +`<p class="g-dsub">Nouns from your Wortschatz list. You see the noun and its meaning, pick der, die or das, and learn which clue predicts it. Words you got wrong come back first.</p>`
    +`<div class="g-glv" role="group" aria-label="Level">${['ALL',...lvs].map(l=>`<button type="button" data-gr="glv" data-v="${l}" class="${l===cur?'on':''}">${l==='ALL'?'All levels':l} · ${ggPool(l).length}</button>`).join('')}</div>`
    +`<div class="g-dacts"><button type="button" class="g-dbtn" data-gr="gstart" data-v="${cur}">Start · 10 words</button><button type="button" data-gr="dclose">Close</button></div>`
    +(rows.length?`<p class="g-dsub">Your accuracy by clue (3+ answers, weakest first):</p><div class="g-tw"><table><tr><th>Clue</th><th>Right</th><th>Accuracy</th></tr>${rows.map(([k,v])=>`<tr><td class="g-hl">${grEsc(k)}</td><td>${v[0]} / ${v[1]}</td><td>${Math.round(v[0]/v[1]*100)}%</td></tr>`).join('')}</table></div>`:'');
  GG=Object.assign(GG||{},{lv:cur,items:null});p.hidden=false;p.scrollIntoView({behavior:'smooth',block:'nearest'});
}
function ggStart(lv){
  const st=ggLoad(),pool=ggPool(lv);if(!pool.length)return;
  const w=v=>st.words[v.w]||[0,0],weak=grShuffle(pool.filter(v=>w(v)[1]>w(v)[0])).slice(0,4);
  const rest=grShuffle(pool.filter(v=>!weak.includes(v)));
  const items=grShuffle([...weak,...rest.slice(0,10-weak.length)]);
  GG={lv,items,i:0,ok:0,miss:[],picked:null};ggRender();
}
function ggRender(){
  const p=ggPanel(),R=GG;if(!p||!R||!R.items)return;
  if(R.i>=R.items.length){
    const st=ggLoad();st.rounds++;ggSave(st);
    const byRule={};R.miss.forEach(m=>{const k=m.rule?m.rule.label:'no clue';byRule[k]=(byRule[k]||0)+1});
    p.innerHTML=`<div class="g-dhead"><b>Gender trainer</b><span>Result</span></div><p class="g-dres"><b>${R.ok} / ${R.items.length}</b> correct${R.ok===R.items.length?' — perfect.':''}</p>`
      +(R.miss.length?`<p class="g-dsub">Review these:</p><ul class="g-dmiss">${R.miss.map(m=>`<li><b lang="de">${gramHtml(m.v.g)}</b> <span class="g-mean">${grEsc(m.v.en)}</span><small>${grEsc(m.why)}</small></li>`).join('')}</ul>`:'')
      +`<div class="g-dacts"><button type="button" class="g-dbtn" data-gr="gstart" data-v="${R.lv}">New round</button><button type="button" data-gr="gmenu">Stats and level</button><button type="button" data-gr="dclose">Close</button></div>`;
    return;
  }
  const v=R.items[R.i];
  p.innerHTML=`<div class="g-dhead"><b>Gender trainer · ${R.lv==='ALL'?'all levels':R.lv}</b><span>${R.i+1} / ${R.items.length}</span></div>`
    +`<p class="g-dq" lang="de"><span class="g-gap">___</span> ${grEsc(v.w)}</p><p class="g-mean">${grEsc(v.en)}</p>`
    +`<div class="g-dopts g-gart" role="group" aria-label="Choose the article">${['der','die','das'].map(a=>`<button type="button" data-gr="gpick" data-a="${a}">${a}</button>`).join('')}</div><div class="g-dfb" aria-live="polite"></div>`;
}
function ggWhy(v,art){
  const r=ggRuleFor(v.w);
  if(!r)return{rule:null,text:`No simple clue for this one: learn it as “${v.g.split(',')[0]}”.`};
  const tag=r.strength==='sure'?'a reliable clue':r.strength==='tendency'?'only a tendency':'a weak clue, right only about half of the time';
  if(r.art===art)return{rule:r,text:`Clue: ${r.label} → ${r.art} (${tag}).`};
  return{rule:r,text:`Exception: ${r.label} usually means ${r.art} (${tag}), but this noun is ${art}.`};
}
function ggPick(a){
  const R=GG;if(!R||!R.items||R.picked!==null)return;const p=ggPanel(),v=R.items[R.i],art=gender(v),right=a===art,why=ggWhy(v,art);
  R.picked=a;if(right)R.ok++;else R.miss.push({v,rule:why.rule,why:why.text});
  const st=ggLoad(),w=st.words[v.w]||[0,0];w[right?0:1]++;st.words[v.w]=w;
  const k=why.rule?why.rule.label:'no clue',rr=st.rules[k]||[0,0];rr[1]++;if(right)rr[0]++;st.rules[k]=rr;ggSave(st);
  p.querySelectorAll('.g-gart button').forEach(b=>{b.disabled=true;if(b.dataset.a===art)b.classList.add('g-right');else if(b.dataset.a===a)b.classList.add('g-wrong')});
  p.querySelector('.g-dfb').innerHTML=`<p class="${right?'g-yes':'g-no'}"><b>${right?'Correct.':'Not quite.'}</b> <span lang="de">${gramHtml(v.g)}</span></p><p>${grEsc(why.text)}</p>`
    +(v.x&&v.x[0]&&v.x[0][0]?`<p class="g-dsub" lang="de">${grEsc(v.x[0][0])}</p>`:'')
    +`<button type="button" class="g-dbtn" data-gr="gnext">${R.i+1>=R.items.length?'See result':'Next'}</button> <a data-gr="go" data-t="gender" class="g-dlink">Open the gender hints</a>`;
  const nb=p.querySelector('[data-gr=gnext]');if(nb)nb.focus({preventScroll:true});
}

document.addEventListener('click',e=>{
  const b=e.target.closest('[data-gr]');if(!b||!b.closest('#v-grammar'))return;
  const a=b.dataset.gr;
  if(a==='tog'){const s=b.closest('.g-sec');grOpenSec(s,s.querySelector('.g-sb2').classList.contains('g-hide'))}
  else if(a==='lv'){GR.lv=b.dataset.v;grApply()}
  else if(a==='all'){const open=b.dataset.v==='1';grSecs().filter(s=>!s.classList.contains('g-off')).forEach(s=>grOpenSec(s,open))}
  else if(a==='go'||a==='layer'){grGo(b.dataset.t)}
  else if(a==='drill'){grDrillStart(b.dataset.t)}
  else if(a==='mix'){grDrillStart('mix')}
  else if(a==='dpick'){grPick(+b.dataset.k)}
  else if(a==='dnext'){GR_RUN.i++;GR_RUN.picked=null;grDrillRender();const p=grPanel(GR_RUN.id);if(p)p.scrollIntoView({block:'nearest'})}
  else if(a==='dclose'){const p=GR_RUN?grPanel(GR_RUN.id):(b.closest('.g-dpanel'));if(p){p.hidden=true;p.innerHTML=''}GR_RUN=null;if(b.closest('#grGen'))GG=null}
  else if(a==='gen'){ggOpen()}
  else if(a==='glv'){GG=Object.assign(GG||{},{lv:b.dataset.v});ggOpen()}
  else if(a==='gstart'){ggStart(b.dataset.v)}
  else if(a==='gpick'){ggPick(b.dataset.a)}
  else if(a==='gnext'){GG.i++;GG.picked=null;ggRender();ggPanel().scrollIntoView({block:'nearest'})}
  else if(a==='gmenu'){ggOpen()}
});
document.addEventListener('keydown',e=>{
  if((e.key==='Enter'||e.key===' ')&&e.target.matches&&e.target.matches('#v-grammar .g-sh')){e.preventDefault();e.target.click()}
});
document.addEventListener('input',e=>{if(e.target&&e.target.id==='grQ'){GR.q=e.target.value.trim().toLowerCase();grApply()}});
