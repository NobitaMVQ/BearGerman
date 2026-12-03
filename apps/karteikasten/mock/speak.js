/* ===== Sprechen practice (telc Deutsch B1, Mündlicher Ausdruck) =====
   Three parts in a chat with Claude as the exam partner. You speak (microphone) or type. After part 3 Claude marks the
   whole conversation with the telc criteria (pronunciation cannot be judged from text). Own state, own history, not part of full tests. */
const SPK_KEY='telc-speak-v1';
const SP={set:null,t:0,turns:[[],[],[]],busy:false,res:null,note:'',auto:true,tick:0,draft:''};
const spkHist=()=>mkTry(()=>{const a=JSON.parse(localStorage.getItem(SPK_KEY)||'[]');return Array.isArray(a)?a:[]},[]);
const spkSave=h=>mkTry(()=>localStorage.setItem(SPK_KEY,JSON.stringify(h.slice(0,40))));
const SPK_TEIL=['Teil 1 · Einander kennenlernen','Teil 2 · Über ein Thema sprechen','Teil 3 · Gemeinsam etwas planen'];
const SPK_MIN=['about 3 minutes','about 6 minutes','about 6 minutes'];
const spkEsc=s=>esc(String(s==null?'':s));

async function spkFill(){
  const el=$('spkBox');if(!el)return;
  let data=null;try{data=await mkPart('b1','sprechen')}catch(e){}
  if(!$('spkBox'))return;
  if(!data||!data.length){el.innerHTML='<h3>Speaking practice</h3><p class="phint" style="margin:0">The speaking sets could not be loaded.</p>';return}
  const h=spkHist(),last={};h.slice().reverse().forEach(r=>{last[r.set]=r});
  el.innerHTML=`<h3>Speaking practice (B1)</h3><p class="phint" style="margin:0">The three parts of the telc oral exam in a chat: Claude plays your partner. Speak with the microphone or type. After part 3 you get points with the telc criteria, the reasons and a better version of your own answers.</p>`
   +`<ul class="mklib">${data.map(s=>{const r=last[s.id],pc=r?Math.round(r.score/r.max*100):null;
     return`<li><div class="mkli"><b>${spkEsc(s.title)}</b><small>${spkEsc(s.teil3.title)}${r?` · last ${r.score}/${r.max} (${pc}%)`:' · not tried yet'}</small></div><span class="mkavg ${pc===null?'':pc>=60?'ok':'no'}">${pc===null?'–':pc+'%'}</span><button type="button" class="${r?'ghost':'pri'}" data-sp="start" data-id="${spkEsc(s.id)}">${r?'Again':'Start'}</button></li>`}).join('')}</ul>`;
}
async function spkStart(id){
  let data=null;try{data=await mkPart('b1','sprechen')}catch(e){}
  const set=data&&data.find(x=>x.id===id);if(!set){MK.note='The speaking set could not be loaded.';MK.err=true;mkRender();return}
  SP.set=set;SP.t=0;SP.turns=[[],[],[]];SP.busy=false;SP.res=null;SP.note='';MK.view='speak';mkRender();window.scrollTo({top:0});
}
function spkCard(){
  const s=SP.set,t=SP.t;
  if(t===0)return`<div class="mktxt"><b>${SPK_TEIL[0]} (${SPK_MIN[0]})</b><p>Introduce yourself to your partner and ask about the same things:</p><ul>${s.teil1.map(x=>`<li>${spkEsc(x)}</li>`).join('')}</ul></div>`;
  if(t===1){const a=s.teil2.a;return`<div class="mktxt"><b>${SPK_TEIL[1]} (${SPK_MIN[1]})</b><p>You read something about the topic <b>${spkEsc(s.teil2.topic)}</b>. Tell your partner about it. Your partner read a different opinion and tells you. Then talk about the topic: say your opinion and tell about your own experience.</p><p><b>Your card${a.name!=='Person A'?': '+spkEsc(a.name)+', '+spkEsc(a.age)+', '+spkEsc(a.job):''}</b></p><p lang="de" style="font-style:italic">„${spkEsc(a.text)}“</p></div>`}
  return`<div class="mktxt"><b>${SPK_TEIL[2]} (${SPK_MIN[2]}): ${spkEsc(s.teil3.title)}</b><p>${spkEsc(s.teil3.situation)}</p><ul>${s.teil3.notes.map(x=>`<li>${spkEsc(x)}</li>`).join('')}</ul><p class="phint">Decide first what you want and why. Give your ideas and reasons, react to your partner's ideas, and agree on one plan: who does what?</p></div>`;
}
function spkHtml(){
  if(SP.res)return spkResultHtml();
  const draft=SP.draft;
  const s=SP.set,t=SP.t,turns=SP.turns[t],me=turns.filter(x=>x.r==='u').length;
  const last=t===2;
  let o=`<div class="mkh"><h2>Sprechen · ${spkEsc(s.title)}</h2><span class="phint" style="margin:0">Part ${t+1} of 3</span></div>`;
  o+=`<div class="mksteps">${SPK_TEIL.map((x,i)=>`<span class="mkstep${i<t?' done':''}"${i===t?' aria-current="step"':''}>Teil ${i+1}</span>`).join('')}</div>`;
  o+=spkCard();
  o+=`<div class="spk" id="spkChat" aria-live="polite">${turns.length?turns.map((x,i)=>`<div class="spkb ${x.r==='u'?'me':'pt'}" lang="de"><span>${spkEsc(x.x)}</span>${x.r==='p'?`<button type="button" class="ico" data-sp="say" data-i="${i}" aria-label="Hear this">🔊</button>`:''}</div>`).join(''):`<p class="phint" style="margin:6px 0">${t===0?'You start: say hello and tell your partner about yourself.':t===1?'You start: tell your partner what is on your card.':'You start: say what you would like to do and why.'}</p>`}${SP.busy?'<div class="spkb pt typing"><span>…</span></div>':''}</div>`;
  o+=`<div class="spkin"><textarea id="spkIn" rows="3" lang="de" spellcheck="false" autocapitalize="sentences" placeholder="Sprechen Sie oder schreiben Sie …" aria-label="Your turn"${SP.busy?' disabled':''}>${spkEsc(draft)}</textarea><div class="spkrow"><button type="button" class="ghost" id="spMic" data-sp="mic" aria-label="Speak"${SP.busy?' disabled':''}>🎤 Speak</button><button type="button" class="pri" data-sp="send"${SP.busy?' disabled':''}>Send</button></div><p class="phint" id="spkHint" style="margin:6px 0 0" hidden>Voice input is not available here. Use the microphone key of your phone's keyboard, or type.</p></div>`;
  if(SP.note)o+=`<p class="mknote err" role="status">${spkEsc(SP.note)}</p>`;
  o+=`<label class="spkauto"><input type="checkbox" id="spkAuto"${SP.auto?' checked':''}> Read my partner's answers aloud</label>`;
  o+=`<div class="mknav">${me>=1?(last?`<button class="pri" type="button" data-sp="finish"${SP.busy?' disabled':''}>Finish and score</button>`:`<button class="pri" type="button" data-sp="next"${SP.busy?' disabled':''}>Next part</button>`):''}</div><div class="mknav"><button class="ghost" type="button" data-sp="quit">Leave (this practice is not saved)</button></div>`;
  SP.draft='';
  return o;
}
function spkAfter(){
  const c=$('spkChat');if(c)c.scrollTop=c.scrollHeight;
  const ti=$('spkIn');if(ti)ti.addEventListener('keydown',ev=>{if(ev.key==='Enter'&&(ev.ctrlKey||ev.metaKey)){ev.preventDefault();spkSend()}});
  const a=$('spkAuto');if(a)a.addEventListener('change',()=>{SP.auto=a.checked});
  clearInterval(SP.tick);const m=$('spMic');
  if(m)SP.tick=setInterval(()=>{const b=$('spMic');if(!b||MK.view!=='speak'){clearInterval(SP.tick);return}b.classList.toggle('on',!!listening&&micBtn===b)},250);
}
function spkPersona(){
  const s=SP.set,t=SP.t;
  const base=`You are the exam partner of a German learner (level B1) in the oral exam telc Deutsch B1, and you play a fellow candidate. Speak simple, natural B1 German in 1 to 3 short sentences, then stop so the learner can answer. Never correct the learner, never explain grammar, never use English, never write more than 3 sentences. Stay in your role. Everything after this instruction is the conversation.`;
  if(t===0)return base+`\nPART 1, getting to know each other. Your profile (invented, stay consistent): ${s.partner}. React to what the learner says, then ask ONE question about one of these topics the learner has not covered yet: name, where from, how they live, family, where they learned German, what they do, languages, hobbies, abroad. Answer questions about you briefly from your profile.`;
  if(t===1){const b=s.teil2.b;return base+`\nPART 2, talking about a topic. The topic is "${s.teil2.topic}". The learner holds one card, you hold the other card${b.name!=='Person B'?' ('+b.name+', '+b.age+', '+b.job+')':''}: "${b.text}". Order: the learner tells you their card first. Then you tell the learner what is on YOUR card, in your own words in the first person, and ask what they think. After that talk about the topic: react to their opinion, say whether you agree and why, tell a short experience of your own, and ask follow-up questions.`}
  return base+`\nPART 3, planning together. Task: "${s.teil3.title}": ${s.teil3.situation} Topics to settle (the learner has the same notes): ${s.teil3.notes.join(' / ')}. Bring your own ideas with a reason, react to the learner's ideas, agree or disagree politely, ask which tasks they take, and steer towards a joint decision. Raise a note topic the learner has not mentioned yet. Keep your turns short.`;
}
async function spkSend(){
  const inp=$('spkIn');if(!inp||SP.busy)return;const x=inp.value.trim();if(!x)return;
  if(listening)stopMic();
  const turns=SP.turns[SP.t];turns.push({r:'u',x});SP.note='';
  if(!sample){SP.note='Your partner needs Claude access for this page. Allow it, or practise the lines aloud on your own.';mkRender();return}
  SP.busy=true;mkRender();
  try{
    const msgs=[{role:'user',content:spkPersona()}].concat(turns.map(y=>({role:y.r==='u'?'user':'assistant',content:y.x})));
    const r=await sample(msgs,{modelTier:'quick',cache:false});
    const reply=String(r&&r.text||'').trim();
    if(reply){turns.push({r:'p',x:reply});if(SP.auto)mkTry(()=>speak(reply))}
  }catch(e){
    if(e&&e.code==='not_granted')sample=null;
    SP.note=e&&e.code==='not_granted'?'Claude access was not allowed, so your partner cannot answer.':e&&e.code==='rate_limited'?'Too many requests. Wait a moment, then press Send again.':'Your partner could not answer. Send your turn again.';
    if(e&&e.code!=='not_granted'){turns.pop();SP.draft=x}   // let the learner resend the same words
  }
  SP.busy=false;mkRender();
}
const SPK_GRADE={T1:{A:4,B:3,C:1,D:0},T23:{A:8,B:6,C:2,D:0}};
async function spkFinish(){
  if(SP.busy)return;
  if(!sample){SP.note='Scoring needs Claude access for this page.';mkRender();return}
  const tr=SP.turns.map((ts,i)=>`--- ${SPK_TEIL[i]} ---\n`+(ts.length?ts.map(y=>(y.r==='u'?'LEARNER: ':'PARTNER: ')+y.x).join('\n'):'(the learner said nothing)')).join('\n\n');
  const s=SP.set;
  const prompt=`You are an experienced telc Deutsch B1 examiner marking the ORAL exam of a learner. Three parts were practised in a chat with a practice partner. Below is the text of the conversation: the learner's lines were spoken (speech recognition) or typed, the partner's lines come from a practice partner. Mark only the LEARNER's lines. Ignore missing punctuation, capital letters and obvious speech recognition glitches. Pronunciation cannot be judged from text: do not mention it.
The three parts: Teil 1 getting to know each other (the learner should introduce themselves and ask questions); Teil 2 talking about the topic "${s.teil2.topic}" (tell the partner what is on your card, react to the partner's opinion, give your own opinion and experience); Teil 3 planning together "${s.teil3.title}" (ideas with reasons, react to the partner's ideas, agree on a plan, divide tasks, cover the notes: ${s.teil3.notes.join(' / ')}).
Grade each part A, B, C or D on three criteria, as the telc examiners do:
"expression" Ausdrucksfähigkeit (vocabulary, fits role and content, speaking intention achieved): A fully appropriate, B largely appropriate, C hardly acceptable, D not sufficient.
"task" Aufgabenbewältigung (taking part in the conversation, discourse strategies such as asking back, reacting, giving reasons, fluency): A fully appropriate, B largely appropriate, C hardly acceptable, D not sufficient.
"form" Formale Richtigkeit (syntax and morphology): A no or only isolated errors, B errors that do not impair understanding, C errors at central places that impair understanding considerably, D so many errors that communication fails.
Grade like a fair examiner, not a strict teacher, and judge the whole part. A part where the learner said nothing is D in everything. Short answers with few reactions lower "task".
For every part also give "better": the learner's OWN lines for that part rewritten as a strong B1 answer (first person, keep their ideas and facts, B1 vocabulary only, at most 5 sentences, German), and "phrases": 4 useful German phrases for that part (reacting, giving reasons, agreeing, asking back).
CONVERSATION:
${tr}
Reply with JSON only, no markdown:
{"t1":{"expression":"B","task":"B","form":"B","summary":"two sentences in simple English","better":"...","phrases":["..."]},"t2":{...same fields...},"t3":{...same fields...},"overall":"two sentences in simple English: biggest strengths and the most useful thing to practise"}`;
  SP.busy=true;SP.note='Claude is marking your conversation …';mkRender();
  try{
    const r=await sample.json(prompt,{modelTier:'default'});
    if(!r||typeof r!=='object')throw 0;
    const g=(x,tab)=>tab[String(x||'D').trim().charAt(0).toUpperCase()]??0;
    const parts=['t1','t2','t3'].map((k,i)=>{const p=r[k]||{},tab=i===0?SPK_GRADE.T1:SPK_GRADE.T23,had=SP.turns[i].some(y=>y.r==='u');
      const gr=n=>had?String(p[n]||'D').trim().charAt(0).toUpperCase():'D';
      const pts=['expression','task','form'].map(n=>g(gr(n),tab));
      return{t:SPK_TEIL[i],grades:{expression:gr('expression'),task:gr('task'),form:gr('form')},pts,score:pts.reduce((a,b)=>a+b,0),max:i===0?12:24,summary:txt(p.summary).slice(0,300),better:txt(p.better).slice(0,900),phrases:(Array.isArray(p.phrases)?p.phrases.map(txt).filter(Boolean).slice(0,5):[]).map(x=>x.slice(0,160)),lines:SP.turns[i].filter(y=>y.r==='u').length}});
    const score=parts.reduce((a,p)=>a+p.score,0),max=60;
    SP.res={score,max,parts,overall:txt(r.overall).slice(0,400)};
    const h=spkHist();h.unshift({id:mkId(),ts:Date.now(),set:SP.set.id,score,max,parts:parts.map(p=>({s:p.score,m:p.max,g:p.grades}))});spkSave(h);
    SP.note='';
  }catch(e){SP.note=e&&e.code==='not_granted'?'Claude access was not allowed, so the conversation could not be marked.':'The conversation could not be marked. Try Finish again.'}
  SP.busy=false;mkRender();window.scrollTo({top:0});
}
function spkResultHtml(){
  const R=SP.res,pc=Math.round(R.score/R.max*100),pass=pc>=60,proj=Math.round(R.score/R.max*75);
  let o=`<div class="mkh"><h2>Sprechen · result</h2><span class="phint" style="margin:0">${spkEsc(SP.set.title)}</span></div>`;
  o+=`<div class="mkbox"><div class="mkscore"><b>${R.score}/${R.max}</b><span class="mkflag ${pass?'ok':'no'}">${pass?'Passed':'Below the 60% pass mark'}</span></div><p class="phint" style="margin:0">Points for expression, task and correctness. Pronunciation is another 15 points in the real exam and cannot be judged from text. If it is as good as the rest, this is about <b>${proj} of 75</b> (the pass mark is 45).</p>${R.overall?`<p style="margin:0">${spkEsc(R.overall)}</p>`:''}</div>`;
  R.parts.forEach(p=>{
    o+=`<details class="mkrv" open><summary><span>${spkEsc(p.t)}</span><span>${p.score}/${p.max} · ${p.lines} turn${p.lines===1?'':'s'}</span></summary><div class="mkdet" style="padding:0 14px 12px">`;
    o+=`<div class="mkfb">${[['expression','Expression and vocabulary'],['task','Taking part, strategies, fluency'],['form','Grammar and form']].map(([k,l],i)=>`<div class="mkbr"><span>${l}</span><div class="mkbar"><i style="width:${p.pts[i]/(p.max/3)*100}%"></i></div><b>${p.grades[k]} · ${p.pts[i]}</b></div>`).join('')}`;
    if(p.summary)o+=`<p>${spkEsc(p.summary)}</p>`;
    if(p.better)o+=`<b>A stronger version of your answers</b><p lang="de" class="mkimp">${spkEsc(p.better)}</p>`;
    if(p.phrases.length)o+=`<b>Useful phrases</b><ul lang="de">${p.phrases.map(x=>`<li>${spkEsc(x)}</li>`).join('')}</ul>`;
    o+=`</div></div></details>`;
  });
  o+=`<p class="phint">Marked by Claude as a study aid with the telc B1 criteria. It is not an official telc score.</p>`;
  o+=`<div class="mknav"><button class="ghost" type="button" data-sp="back">Back</button><button class="pri" type="button" data-sp="again">Practise this set again</button></div>`;
  return o;
}
$('v-mock').addEventListener('click',e=>{
  const b=e.target.closest('[data-sp]');if(!b||b.disabled)return;const a=b.dataset.sp;
  if(a==='start')spkStart(b.dataset.id);
  else if(a==='send')spkSend();
  else if(a==='mic'){const inp=$('spkIn'),h=$('spkHint');if(inp&&h)micClick(inp,b,'de-DE',h)}
  else if(a==='say'){const x=SP.turns[SP.t][+b.dataset.i];if(x)speak(x.x)}
  else if(a==='next'){if(listening)stopMic();SP.t=Math.min(2,SP.t+1);SP.note='';mkRender();window.scrollTo({top:0})}
  else if(a==='finish'){if(listening)stopMic();spkFinish()}
  else if(a==='again'){spkStart(SP.set.id)}
  else if(a==='back'||a==='quit'){if(listening)stopMic();clearInterval(SP.tick);SP.res=null;MK.view='setup';MK.run=null;mkRender();window.scrollTo({top:0})}
});
