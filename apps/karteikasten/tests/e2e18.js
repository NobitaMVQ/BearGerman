const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2],SHOTS=process.argv[3];
const CT={'.html':'text/html','.json':'application/json','.mp3':'audio/mpeg','.pdf':'application/pdf'};
const log=[];const ok=(c,m)=>log.push((c?'PASS ':'FAIL ')+m);
const mk=(i,parts)=>{const ps=parts.map(([p,item,score])=>({p,secs:60,score,max:10,t:'x',item}));
  return {kind:'mock',id:'f'+i,ts:Date.now()-i*86400000,lv:'b2',mode:'full',i:0,parts:ps,score:ps.reduce((s,x)=>s+x.score,0),max:ps.length*10,pct:50,done:1}};
(async()=>{
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844}});
 // two sets that share the same ads were both tried once; the rest of the library untouched
 const hist=[mk(0,[['lesen3','b2-lesen3-09',8]]),mk(1,[['lesen3','b2-lesen3-10',4]])];
 await ctx.addInitScript(h=>{try{if(!localStorage.getItem('seeded')){localStorage.setItem('telc-mock-v1',JSON.stringify(h));localStorage.setItem('seeded','1')}}catch(e){}},hist);
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://test.local/index.html#mock');await pg.waitForSelector('.mkcov');
 await pg.click('[data-act=lv][data-v=b2]');await pg.waitForSelector('.mkcov');
 const cov=await pg.$$eval('.mkcov',r=>r.map(x=>x.textContent.replace(/\s+/g,' ').trim()));
 ok(/Lesen 3.*1 of 25/.test(cov[2]),'two sets with the same ads count once in coverage: '+cov[2]);
 ok(/Lesen 3.*of 25/.test(cov[2]),'library total is distinct texts: 30 sets - 1 withdrawn - 4 twin pairs = 25: '+cov[2]);
 const idx=await pg.evaluate(()=>fetch('exam/index.json').then(r=>r.json()));
 ok(idx.dupes.includes('b2-lesen3-21')&&idx.families['b2-lesen3-10']==='b2-lesen3-09','index lists the duplicate and the family');
 // build many tests: never a twin of a tried set, never a true duplicate, while unseen sets exist
 const picks=[];
 await pg.click('[data-act=mode][data-v=lesen3]');
 for(let i=0;i<30;i++){await pg.click('[data-act=start]');await pg.waitForSelector('#mkForm');
   picks.push(await pg.evaluate(()=>JSON.parse(localStorage.getItem('telc-mock-v1-draft')).parts[0].item));
   await pg.click('[data-act=quit]');await pg.waitForSelector('[data-act=discard]');await pg.click('[data-act=discard]');await pg.click('[data-act=mode][data-v=lesen3]')}
 ok(!picks.includes('b2-lesen3-09')&&!picks.includes('b2-lesen3-10'),'30 tests never pick a set whose twin you already did');
 ok(!picks.includes('b2-lesen3-21'),'true duplicate b2-lesen3-21 is never served');
 const u=new Set(picks);ok(u.size>8,'other sets still come up ('+u.size+' different)');
 console.log(log.join('\n'));console.log('pageerrors:',errs.length?errs.join(';'):'none');await b.close();
})().catch(e=>{console.log(log.join('\n'));console.log('CRASH',e.message);process.exit(1)});
