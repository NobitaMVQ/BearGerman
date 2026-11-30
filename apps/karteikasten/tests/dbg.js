const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2];
const CT={'.html':'text/html','.json':'application/json','.m4a':'audio/mp4','.pdf':'application/pdf'};
const data=(lv,p)=>JSON.parse(fs.readFileSync(path.join(ROOT,'exam',lv,p+'.json'),'utf8'));
const out=[];
(async()=>{
 const b=await chromium.launch();
 for(const lv of ['b1','b2']){
  const ctx=await b.newContext({viewport:{width:390,height:844}});
  await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
    if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
  const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
  await pg.goto('http://test.local/index.html#mock');
  await pg.waitForSelector('[data-act=start]:not([disabled])');
  if(lv==='b2')await pg.click('[data-act=lv][data-v=b2]');
  await pg.click('[data-act=start]');await pg.waitForSelector('#mkForm');
  const draft=await pg.evaluate(()=>JSON.parse(localStorage.getItem('telc-mock-v1-draft')));
  let total=0,doubleGap=0;
  for(let i=0;i<draft.parts.length;i++){
    const o=draft.parts[i];await pg.click('.mkstep:nth-child('+(i+1)+')');await pg.waitForSelector('#mkForm');
    if(o.p==='hoeren'){
      const gs=[];const all=data(lv,'hoeren');o.g.forEach(k=>{const[id,gi]=k.split('#');gs.push(all.find(x=>x.id===id).groups[+gi])});
      for(let g=0;g<gs.length;g++)for(let k=0;k<gs[g].statements.length;k++){total++;await pg.evaluate(([g,k,v])=>document.querySelector('input[name="h'+g+'_'+k+'"][value="'+v+'"]').click(),[g,k,gs[g].statements[k].answer?'1':'0'])}
      continue}
    if(o.p==='schreiben')continue;
    const it=data(lv,o.p).find(x=>x.id===o.item);
    if(o.p==='lesen1')for(let t=0;t<it.texts.length;t++){if(it.texts[t].answer==null)continue;total++;await pg.selectOption('select[data-key="'+t+'"]',String(it.texts[t].answer))}
    if(o.p==='lesen2')for(let q=0;q<it.questions.length;q++){total++;await pg.evaluate(([q,v])=>document.querySelector('input[name="q'+q+'"][value="'+v+'"]').click(),[q,it.questions[q].answer])}
    if(o.p==='lesen3')for(let s=0;s<it.situations.length;s++){total++;await pg.selectOption('select[data-key="'+s+'"]',it.situations[s].answer||'x')}
    if(o.p==='sprach1')for(const bl of it.blanks){total++;if(bl.answer.includes('---'))doubleGap++;await pg.evaluate(([n,v])=>[...document.querySelectorAll('input[name="g'+n+'"]')].find(x=>x.value===v).click(),[bl.n,bl.answer])}
    if(o.p==='sprach2')for(const bl of it.blanks){total++;const w=it.bank.find(x=>x.toLowerCase()===bl.answer.toLowerCase());await pg.selectOption('select[data-key="'+bl.n+'"]',w)}
  }
  await pg.click('.mkstep:nth-child('+draft.parts.length+')');
  console.log(await pg.evaluate(()=>document.querySelector("#mkRoot").innerText.slice(0,400)+" || "+[...document.querySelectorAll(".mknav button")].map(b=>b.dataset.act).join(",")));process.exit(0);
  if(await pg.$('.mknote'))console.log(await pg.evaluate(()=>document.querySelector("#mkRoot").innerText.slice(0,400)+" || "+[...document.querySelectorAll(".mknav button")].map(b=>b.dataset.act).join(",")));process.exit(0);
  await pg.waitForSelector('.mkscore');
  const pct=await pg.textContent('.mkscore b'),pts=await pg.textContent('.mkbox .phint'),flag=await pg.textContent('.mkflag');
  const wrong=await pg.$$eval('.mkrw.no',r=>r.map(x=>x.textContent.slice(0,90)));
  out.push(lv.toUpperCase()+': answered '+total+' questions correctly (incl. '+doubleGap+' double-gap) -> '+pct+' | '+pts.trim()+' | '+flag+' | wrong rows: '+wrong.length+(wrong.length?' '+JSON.stringify(wrong):'')+' | pageerrors: '+(errs.length?errs.join(';'):'none'));
  await ctx.close();
 }
 console.log(out.join('\n'));await b.close();
})().catch(e=>{console.log(out.join('\n'));console.log('CRASH',e.message);process.exit(1)});
