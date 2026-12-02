/* Word-order tip shown under every example sentence (Wortschatz cards).
   Rule-based and deliberately conservative: it only labels what it can recognise
   (time / reason / manner / place, pronouns, negation, verb brackets, clause types)
   and shows nothing when it cannot find the finite verb with confidence. */
const WO_SUBJ=new Set('ich du er sie es wir ihr man'.split(' '));
const WO_OBJPRON=new Set('mich dich ihn es uns euch ihnen ihm mir dir sich'.split(' '));
const WO_FIN=new Set(('bin bist ist sind seid war warst waren wart habe hast hat haben habt hatte hattest hatten wird werde wirst werden wurde wurden '
 +'kann kannst können könnt konnte konnten muss musst müssen müsst musste mussten will willst wollen wollt wollte wollten soll sollst sollen sollt sollte sollten '
 +'darf darfst dürfen dürft durfte durften mag magst mögen möchte möchtest möchten möchtet würde würden würdest hätte hätten wäre wären könnte könnten müsste müssten dürfte lasse lässt').split(' '));
const WO_DET=new Set(('der die das den dem des ein eine einen einem einer eines kein keine keinen keinem keiner mein meine meinen meinem meiner dein deine deinen deinem deiner '
 +'sein seine seinen seinem seiner ihre ihren ihrem ihrer unser unsere unseren unserem euer eure diese diesen diesem dieser dieses jede jeden jedem jeder jedes alle allen aller viele vielen wenige '
 +'einige manche beide mehrere etwas viel wenig ganz ganze ganzen ganzem').split(' '));
const WO_PREP=new Set('in im ins auf an am ans bei beim neben hinter über unter vor vors zwischen zu zum zur nach aus von vom durch gegenüber entlang bis für um gegen ohne mit per wegen dank trotz aufgrund seit während ab'.split(' '));
const WO_TIMEW=new Set(('heute morgen gestern jetzt oft immer nie niemals manchmal selten bald schon noch ständig täglich wöchentlich monatlich jährlich dann danach davor zuerst früher später sofort gleich '
 +'nachts morgens abends mittags vormittags nachmittags montags dienstags mittwochs donnerstags freitags samstags sonntags neulich vorhin kürzlich endlich plötzlich meistens normalerweise häufig regelmäßig derzeit momentan inzwischen zurzeit nachher anschließend bisher vorher').split(' '));
const WO_PLACEW=new Set('hier dort da draußen drinnen oben unten überall irgendwo nirgends nirgendwo zuhause dorthin dahin hierher links rechts geradeaus weg zurück'.split(' '));
const WO_MANNERW=new Set('gern gerne schnell langsam gut schlecht zusammen allein alleine kostenlos pünktlich freiwillig vorsichtig laut leise bequem richtig falsch genau leicht schwer fleißig ruhig höflich ehrlich gemeinsam einzeln telefonisch schriftlich online persönlich sorgfältig'.split(' '));
const WO_REASONW=new Set('deshalb deswegen darum daher trotzdem folglich'.split(' '));
const WO_TNOUN=new Set(('montag dienstag mittwoch donnerstag freitag samstag sonntag morgen abend mittag nachmittag vormittag nacht wochenende sommer winter frühling herbst januar februar märz april mai juni juli august september oktober november dezember '
 +'jahr jahre jahren monat monate monaten woche wochen tag tage tagen stunde stunden minute minuten sekunde sekunden uhr semester feierabend mitternacht weihnachten ostern kindheit zukunft vergangenheit').split(' '));
const WO_EVENT=new Set('abflug abfahrt beginn ende start schluss mittagspause essen arbeit schule unterricht frühstück mittagessen abendessen studium ausbildung kurs pause urlaub mauerfall prüfung abschluss umzug hochzeit geburt ankunft abfahrt vorlesung training sport konzert film spiel'.split(' '));
const WO_PARTICLE=new Set('auch nur doch mal ja eben eigentlich bitte denn wohl halt sehr ziemlich besonders wirklich fast ganz so leider vielleicht natürlich bestimmt'.split(' '));
const WO_SENTADV=new Set('tatsächlich leider hoffentlich vielleicht natürlich bestimmt wahrscheinlich glücklicherweise übrigens eigentlich trotzdem'.split(' '));
const WO_PRED=new Set('sehr zu ziemlich'.split(' '));
const WO_SEP=new Set('an auf aus ab ein mit vor weg zurück zu nach fest fort her hin los um statt teil vorbei heraus herunter hinaus hinein'.split(' '));
const WO_SUB=new Set('weil dass daß wenn obwohl damit ob als indem während bevor nachdem falls sodass sobald solange bis seitdem weshalb weswegen sooft'.split(' '));
const WO_REL=new Set('der die das den dem dessen deren welche welcher welches welchen was wo'.split(' '));
const WO_Q=new Set('was wer wen wem wessen wie wo wohin woher wann warum wieso weshalb weswegen welche welcher welches welchen welchem wofür womit worauf worüber woran wovon wozu'.split(' '));
// verbs with a fixed preposition: stem -> preposition (checked against the verb tokens of the sentence)
const WO_VPREP={wart:'auf',freu:'auf|über',denk:'an',erinner:'an',interessier:'für',bewirb:'um|bei',bewerb:'um|bei',kümmer:'um',nehm:'an',träum:'von',sprech:'über|von|mit',spricht:'über|von|mit',
 beschwer:'über|bei',ärger:'über',hängt:'von',besteh:'aus|auf',glaub:'an',aufhoff:'auf',verlass:'auf',entscheid:'für|gegen',begeister:'für',bitt:'um',frag:'nach',such:'nach',lach:'über',
 diskutier:'über',vorbereit:'auf|für',reagier:'auf',verzicht:'auf',leid:'unter',riech:'nach',halt:'von',gewöhn:'an',beginn:'mit',aufhör:'mit',anfang:'mit',fang:'mit',beschäftig:'mit',telefonier:'mit',rechn:'mit',
 arbeit:'mit',treff:'mit',gehör:'zu',gratulier:'zu',angst:'vor',fürcht:'vor',warn:'vor',schütz:'vor',erzähl:'von|über',berichte:'über|von',konzentrier:'auf',bestehen:'aus'};

function woTok(s){return(s.replace(/[„“"”«»]/g,'').match(/[\p{L}\p{N}][\p{L}\p{N}.\-’':]*/gu)||[]).map(x=>x.replace(/[.\-’':]+$/,''))}
function woLc(w){return w.toLowerCase()}
function woCap(w){return /^\p{Lu}/u.test(w)}
/* noun phrase starting at i: [det/adjectives] noun, or a single pronoun. Returns end index (exclusive) or i when none */
function woNP(t,i){
  if(i>=t.length)return i;
  if(WO_OBJPRON.has(woLc(t[i]))&&!woCap(t[i]))return i+1;
  let j=i;while(j<t.length&&j<i+4&&!woCap(t[j])&&!WO_PREP.has(woLc(t[j]))&&!WO_FIN.has(woLc(t[j]))&&woLc(t[j])!=='nicht')j++;
  if(j<t.length&&woCap(t[j]))return j+1;
  return i;
}
/* does an adverbial start at index i? returns {k:kind,e:end} */
function woChunk(t,i,vp){
  const w=woLc(t[i]),nx=t[i+1]?woLc(t[i+1]):'';
  if(w==='nicht')return{k:'neg',e:i+1};
  if(WO_REASONW.has(w))return{k:'reason',e:i+1};
  if(WO_TIMEW.has(w)&&!(w==='morgen'&&woCap(t[i])))return{k:'time',e:i+1};
  if(WO_PLACEW.has(w))return{k:'place',e:i+1};
  if(WO_MANNERW.has(w))return{k:'manner',e:i+1};
  if(w==='zu'&&nx==='hause')return{k:'place',e:i+2};
  if(w==='nach'&&nx==='hause')return{k:'place',e:i+2};
  if(w==='zu'&&nx==='fuß')return{k:'manner',e:i+2};
  if(/^(\d+|ein|eine|zwei|drei|vier|fünf|sechs|sieben|acht|neun|zehn|zwölf|zwanzig|dreißig|halbe|halbe)$/.test(w)&&nx&&WO_TNOUN.has(nx))return{k:'time',e:i+2};
  if(/^(jeden|jede|jedes|diesen|diese|dieses|letzten|letzte|nächsten|nächste|vorigen|ganzen|ganze|ganzes)$/.test(w)&&nx&&WO_TNOUN.has(nx))return{k:'time',e:i+2};
  if(/^(den|die|das)$/.test(w)&&/^(ganzen|ganze|ganzes)$/.test(nx)&&t[i+2]&&WO_TNOUN.has(woLc(t[i+2])))return{k:'time',e:i+3};
  if(!WO_PREP.has(w))return null;
  // preposition phrases
  const e=woNP(t,i+1);if(e===i+1&&!/^\d/.test(t[i+1]||''))return null;
  // time: prep + (digits/words) + time noun
  let j=i+1,tn=-1;while(j<t.length&&j<i+5){const x=woLc(t[j]);if(WO_TNOUN.has(x)){tn=j;break}if(woCap(t[j]))break;j++}
  const eventNoun=woNP(t,i+1)>i+1&&WO_EVENT.has(woLc(t[woNP(t,i+1)-1]));
  if(/^(am|im|um|gegen|bis|ab|seit|vor|nach|in|zum|vom|während)$/.test(w)&&tn>0)return{k:'time',e:tn+1};
  if(/^(vor|nach|während|seit|bis)$/.test(w)&&eventNoun)return{k:'time',e:woNP(t,i+1)};
  if(w==='während'||w==='seit')return{k:'time',e:e>i+1?e:i+2};
  if(/^(wegen|dank|trotz|aufgrund)$/.test(w))return{k:'reason',e:e>i+1?e:i+2};
  if(/^(mit|ohne|per)$/.test(w)){
    if(vp&&vp.split('|').includes(w))return{k:'pobj',e:e>i+1?e:i+2};
    return{k:'manner',e:e>i+1?e:i+2};}
  if(vp&&vp.split('|').includes(w))return{k:'pobj',e:e>i+1?e:i+2};
  if(w==='bei'&&!WO_OBJPRON.has(nx)&&!/^(uns|euch|mir|dir|ihm|ihr|ihnen)$/.test(nx))return{k:'other',e:e>i+1?e:i+2};
  if(/^(in|im|ins|auf|an|am|ans|bei|beim|neben|hinter|unter|vor|vors|zwischen|zu|zum|zur|nach|entlang|gegenüber)$/.test(w))return{k:'place',e:e>i+1?e:i+2};
  return{k:'other',e:e>i+1?e:i+2};
}
function woPrepOf(toks){ // preposition(s) the sentence's verb(s) take
  const cand=[];for(const x of toks){const w=woLc(x).replace(/^ge/,'');for(const s in WO_VPREP){if(w.startsWith(s)&&w.length<=s.length+4){cand.push(WO_VPREP[s]);}}}
  return cand.join('|')||'';
}
const WO_LAB={subj:'Wer?',verb:'Verb',time:'Wann?',reason:'Warum?',manner:'Wie?',place:'Wo?',obj:'Was?',pron:'Wem?',neg:'nicht',v2:'Verb 2',pobj:'Verb + prep.',other:'Phrase',pred:'Predicate',adv:'Adverb',sub:'Clause',wh:'W-word',conj:'Conj.'};
const WO_NAME={time:'Wann? (time)',reason:'Warum? (reason)',manner:'Wie? (manner)',place:'Wo? (place)'};
const WO_ORDER={time:1,reason:2,manner:3,place:4};

function woAnalyse(s){
  const text=s.trim();if(!text)return null;
  const raw=woTok(text),t=raw.slice();if(t.length<3)return null;
  const low=t.map(woLc);
  const q=/\?\s*$/.test(text);
  // subordinate clause first: "Wenn …, haben wir …"
  if(WO_SUB.has(low[0])&&text.includes(',')){
    return{segs:[{k:'conj',x:t[0]},{k:'sub',x:'… verb at the END'}],tip:'Clause with “'+t[0]+'”: the conjugated verb goes to the end of that clause. If this clause comes first, the main clause that follows starts with the verb (verb–subject), then the rest.'};
  }
  if(/!\s*$/.test(text))return null;
  const m=text.match(/,\s*(\p{L}+)/u);
  if(m){
    const c=woLc(m[1]);
    if(WO_SUB.has(c)){const last=t[t.length-1];return{segs:[{k:'sub',x:'main clause'},{k:'conj',x:m[1]},{k:'sub',x:'… '},{k:'verb',x:last}],tip:'After “'+m[1]+'” the conjugated verb jumps to the very end of its clause (here: “'+last+'”).'}}
    if(WO_REL.has(c)&&!q){const last=t[t.length-1];return{segs:[{k:'sub',x:'main clause'},{k:'conj',x:m[1]},{k:'sub',x:'… '},{k:'verb',x:last}],tip:'Relative clause: after “'+m[1]+'” the conjugated verb also goes to the end of the clause.'}}
    return null; // other multi-clause sentences: not analysed
  }
  if(q){
    if(WO_Q.has(low[0]))return{segs:[{k:'wh',x:t[0]},{k:'verb',x:t[1]},{k:'subj',x:t.slice(2).join(' ')}],tip:'W-question: W-word first, then the verb in 2nd place, then the subject.'};
    if(WO_FIN.has(low[0])||!woCap(t[0])||true){const sp=WO_SUBJ.has(low[1]||'');return{segs:[{k:'verb',x:t[0]},{k:'subj',x:sp?t[1]:t.slice(1).join(' ')}].concat(sp&&t.length>2?[{k:'obj',x:t.slice(2).join(' ')}]:[]),tip:'Yes/no question: the verb comes first, then the subject.'}}
  }
  if(/!\s*$/.test(text))return null;
  if(low[0]==='bitte')return null;
  // ---- main clause: find the finite verb (position 2) ----
  let vi=-1,first=null;
  const c0=woChunk(t,0,'');
  if(WO_SUBJ.has(low[0])){vi=1;first='subj'}
  else if(WO_SENTADV.has(low[0])&&t.length>2){vi=1;first='adv'}
  else if(c0&&c0.k!=='neg'&&c0.e<t.length){vi=c0.e;first=c0.k}
  else if(WO_DET.has(low[0])||WO_FIN.has(low[1]||'')){
    for(let k=1;k<Math.min(7,t.length);k++)if(WO_FIN.has(low[k])&&!woCap(t[k])){vi=k;break}
    if(vi<0&&WO_DET.has(low[0])&&t[1]&&woCap(t[1])&&t[2]&&!woCap(t[2])&&!WO_DET.has(low[2])&&!WO_PREP.has(low[2])&&!WO_TIMEW.has(low[2])&&!WO_PLACEW.has(low[2])&&!WO_PARTICLE.has(low[2]))vi=2;
  }else if(woCap(t[0])&&t[1]&&!woCap(t[1])&&!WO_DET.has(low[1])&&!WO_PREP.has(low[1])&&!WO_TIMEW.has(low[1])&&!WO_PLACEW.has(low[1])&&!WO_PARTICLE.has(low[1])&&!WO_MANNERW.has(low[1])&&!/^(und|oder|aber|denn|ist|sind)$/.test(low[1])&&!low.slice(2).some(x=>WO_FIN.has(x))||WO_FIN.has(low[1]||'')){vi=1}
  if(vi>=1&&first!=='subj'&&first!=='adv'&&!WO_FIN.has(low[vi]||'')){for(let k=vi+1;k<Math.min(vi+4,t.length);k++)if(WO_FIN.has(low[k])&&!woCap(t[k])){vi=k;break}}
  if(vi<1||vi>=t.length)return null;
  if(!first){
    const after=low[vi+1];
    first=WO_SUBJ.has(after||'')?'obj':'subj';
  }
  const segs=[];
  segs.push({k:first,x:t.slice(0,vi).join(' ')});
  segs.push({k:'verb',x:t[vi]});
  let a=vi+1;
  if(first!=='subj'){ // subject follows the verb
    if(WO_SUBJ.has(low[a]||'')){segs.push({k:'subj',x:t[a]});a++}
    else{const e=woNP(t,a);if(e>a){segs.push({k:'subj',x:t.slice(a,e).join(' ')});a=e}}
  }
  let end=t.length,bracket=null,predic=null;
  if(end>a){
    const lw=low[end-1];
    const vform=/^(ge|be|ver|zer|ent|er|emp|miss)\p{L}{2,}(t|en)$/u.test(lw)||/^\p{L}+ge\p{L}+(t|en)$/u.test(lw)||/^\p{L}{3,}en$/u.test(lw)||/^(wohnt|gewesen|sein)$/.test(lw);
    const pred=!vform&&WO_FIN.has(low[vi]);
    if(WO_FIN.has(low[vi])&&vform&&!woCap(t[end-1])&&end-1>=a&&!WO_TIMEW.has(lw)&&!WO_PLACEW.has(lw)&&!WO_MANNERW.has(lw)&&lw!=='nicht'&&!WO_PARTICLE.has(lw)&&!WO_PREP.has(lw)){bracket=t[end-1];end--}
    else if(pred&&!woCap(t[end-1])&&!WO_PREP.has(lw)&&!WO_TIMEW.has(lw)&&!WO_PLACEW.has(lw)&&lw!=='nicht'&&end-1>=a){predic=t[end-1];end--}
    else if(!WO_FIN.has(low[vi])&&WO_SEP.has(lw)&&end-1>=a){bracket=t[end-1];end--}
  }
  const vp=woPrepOf([t[vi]].concat(bracket?[bracket]:[]));
  // scan the middle field
  const mid=[];let i=a,buf=[];
  const flush=()=>{if(buf.length){const x=buf.join(' ');if(!buf.every(w=>WO_PARTICLE.has(woLc(w))))mid.push({k:'obj',x});buf=[]}};
  while(i<end){
    const w=woLc(t[i]);
    if(WO_OBJPRON.has(w)&&!woCap(t[i])){flush();mid.push({k:'pron',x:t[i]});i++;continue}
    const c=woChunk(t,i,vp);
    if(c&&c.e<=end){flush();const tx=t.slice(i,c.e).join(' ');const lm=mid[mid.length-1];if(c.k==='time'&&lm&&lm.k==='time')lm.x+=' '+tx;else mid.push({k:c.k,x:tx});i=c.e;continue}
    buf.push(t[i]);i++;
  }
  flush();
  segs.push(...mid);
  if(bracket)segs.push({k:'v2',x:bracket});
  if(predic)segs.push({k:'pred',x:predic});
  return{segs,mid,first,bracket,verbPos:vi,firstText:t.slice(0,vi).join(' ')};
}

function woTip(r){
  if(r.tip)return r.tip;
  const ad=r.mid.filter(x=>WO_ORDER[x.k]);const kinds=ad.map(x=>x.k);
  const out=[];
  if(r.first!=='subj')out.push('Position 1 is “'+r.firstText+'” (not the subject), so the verb stays in 2nd place and the subject moves behind it.');
  if(kinds.length){
    const multi=kinds.length>1;
    let bad=null;for(let a=0;a<kinds.length&&!bad;a++)for(let b=a+1;b<kinds.length;b++)if(WO_ORDER[kinds[a]]>WO_ORDER[kinds[b]]){bad=[ad[a].k,ad[b].k];break}
    out.push('Order after the verb: Wer → Wem → Was → Wann → Warum → Wie → Wo'+(multi&&!bad?' – this sentence follows it.':'.'));
    if(r.mid.some(x=>x.k==='obj'))out.push('Noun objects (Was?) usually come before Wie? and Wo?.');
    if(bad)out.push('Here '+WO_NAME[bad[0]]+' comes before '+WO_NAME[bad[1]]+': possible for emphasis, but the default is the order above.');
  }
  const pr=r.mid.findIndex(x=>x.k==='pron'),ob=r.mid.findIndex(x=>x.k==='obj');
  if(pr>=0)out.push('Pronouns stand early, right after the verb (or subject), before noun objects.'+(ob>=0&&ob<pr?' Here the order differs.':''));
  if(r.bracket)out.push('The 2nd verb part (“'+r.bracket+'”) goes to the very end.');
  if(!out.length)out.push('Verb in 2nd place.');
  return out.join(' ');
}

function grOrder(s){
  let r;try{r=woAnalyse(s)}catch(e){return''}
  if(!r)return'';
  const segs=r.segs.filter(x=>x.x);
  const head=segs.map(x=>`<th>${WO_LAB[x.k]||x.k}</th>`).join('');
  const row=segs.map(x=>`<td class="${x.k==='verb'||x.k==='v2'?'wo-v':''}" lang="de">${esc(x.x)}</td>`).join('');
  return`<div class="wo"><div class="wot"><table><tr>${head}</tr><tr>${row}</tr></table></div><span class="wo-tip">${esc(woTip(r))}</span></div>`;
}
