/* Grammar tab: toggles, level filter, search, deep links. Exposes grOpen(topicId) and the gap-tag map used by the mock test. */
const GR={lv:'all',q:'',pending:null};
const GR_TAG={
  'art-case':['def-art','Articles and case endings'],'adj-ending':['adj-endings','Adjective endings'],'pers-pron':['personal','Personal pronouns'],
  'reflexive':['reflexive-verbs','Reflexive pronouns and verbs'],'rel-pron':['rel-ext','Relative pronouns and clauses'],'prep':['prepositions','Prepositions and case'],
  'da-compound':['verb-prep','Verbs with prepositions and da-/wo- compounds'],'conj':['connectors','Conjunctions and connectors'],'conj-pair':['conj-pairs','Two-part conjunctions'],
  'wenn-als':['wenn-als-ob','wenn / als / wann / da'],'modal':['modal','Modal verbs'],'konj2':['konjunktiv','Konjunktiv II'],'aux':['passiv-ext','Perfekt, Passiv and auxiliary verbs'],
  'verb-form':['perfekt','Verb forms and tenses'],'question-word':['questions','Question words'],'comparison':['komparativ','Comparison'],'negation':['negation','Negation'],
  'noun-form':['nouns-plural','Plural and noun forms'],'vocab':[null,'Vocabulary and meaning']
};
const grRoot=()=>document.getElementById('grRoot');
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
function grFlush(){if(GR.pending){const id=GR.pending;GR.pending=null;setTimeout(()=>grGo(id),60)}}
function grOpen(id){GR.pending=id;if(location.hash==='#grammar')grFlush();else location.hash='grammar'}
function renderGrammar(){grApply();grFlush()}
document.addEventListener('click',e=>{
  const b=e.target.closest('[data-gr]');if(!b||!b.closest('#v-grammar'))return;
  const a=b.dataset.gr;
  if(a==='tog'){const s=b.closest('.g-sec');grOpenSec(s,s.querySelector('.g-sb2').classList.contains('g-hide'))}
  else if(a==='lv'){GR.lv=b.dataset.v;grApply()}
  else if(a==='all'){const open=b.dataset.v==='1';grSecs().filter(s=>!s.classList.contains('g-off')).forEach(s=>grOpenSec(s,open))}
  else if(a==='go'||a==='layer'){grGo(b.dataset.t)}
});
document.addEventListener('keydown',e=>{
  if((e.key==='Enter'||e.key===' ')&&e.target.matches&&e.target.matches('#v-grammar .g-sh')){e.preventDefault();e.target.click()}
});
document.addEventListener('input',e=>{if(e.target&&e.target.id==='grQ'){GR.q=e.target.value.trim().toLowerCase();grApply()}});
