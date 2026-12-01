const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2];
const CT={'.html':'text/html','.json':'application/json','.mp3':'audio/mpeg','.pdf':'application/pdf'};
const log=[];const ok=(c,m)=>log.push((c?'PASS ':'FAIL ')+m);
// attempt: full test with Lesen 3 = b1-lesen3-03 (withdrawn) and Lesen 1 = a normal exercise (failed, so it also appears under "Parts to retry")
const att={kind:'mock',id:'a1',ts:Date.now()-86400000,lv:'b1',mode:'full',i:0,done:1,score:3,max:20,pct:15,
 parts:[{p:'lesen1',secs:60,score:1,max:10,t:'x',item:'b1-lesen1-01'},{p:'lesen3',secs:60,score:2,max:10,t:'IRIS',item:'b1-lesen3-03'}]};
(async()=>{
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844}});
 await ctx.addInitScript(h=>{try{if(!localStorage.getItem('seeded')){localStorage.setItem('telc-mock-v1',JSON.stringify([h]));localStorage.setItem('seeded','1')}}catch(e){}},att);
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://test.local/index.html#mock');await pg.waitForSelector('.mkhist');
 // the withdrawn exercise is not offered under "Parts to retry"
 const weak=await pg.$$eval('.mkbox > .mkprac li',l=>l.map(x=>x.textContent.replace(/\s+/g,' ').trim()));
 ok(weak.length===1&&/Lesen 1/.test(weak[0]),'"Parts to retry" lists Lesen 1 only, not the withdrawn Lesen 3: '+JSON.stringify(weak));
 // retake the whole test from the history
 await pg.click('[data-act=open]');await pg.click('.mkdet [data-act=retake]');await pg.waitForSelector('#mkForm',{timeout:10000});
 const d=await pg.evaluate(()=>JSON.parse(localStorage.getItem('telc-mock-v1-draft')));
 ok(d.parts.length===2&&d.mode==='retake','retake starts with both parts');
 const l1=d.parts.find(p=>p.p==='lesen1'),l3=d.parts.find(p=>p.p==='lesen3');
 ok(l1.item==='b1-lesen1-01','Lesen 1 keeps the same exercise');
 ok(l3.item!=='b1-lesen3-03'&&!!l3.item,'withdrawn Lesen 3 was replaced by another exercise: '+l3.item);
 const note=await pg.textContent('.mknote');ok(/Lesen 3/.test(note)&&/taken out of the library/.test(note),'the run explains the swap: '+note.slice(0,80));
 console.log(log.join('\n'));console.log('pageerrors:',errs.length?errs.join(';'):'none');await b.close();
})().catch(e=>{console.log(log.join('\n'));console.log('CRASH',e.message);process.exit(1)});
