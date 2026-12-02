const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2],SHOTS=process.argv[3];
const CT={'.html':'text/html','.json':'application/json','.mp3':'audio/mpeg','.pdf':'application/pdf'};
const log=[];const ok=(c,m)=>log.push((c?'PASS ':'FAIL ')+m);
(async()=>{
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,colorScheme:'dark'});
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://test.local/index.html');await pg.waitForTimeout(1500);
 await pg.evaluate(()=>{document.querySelector('[data-v=words]').click()});await pg.waitForTimeout(500);
 const r=await pg.evaluate(()=>{const o=grOrder('Ich sitze den ganzen Tag im Globus.');return o});
 ok(/<th>Wer\?<\/th><th>Verb<\/th><th>Wann\?<\/th><th>Wo\?<\/th>/.test(r)&&/den ganzen Tag/.test(r)&&/im Globus/.test(r)&&/Wer → Wem → Was → Wann → Warum → Wie → Wo/.test(r),'user sample: table Wer? Verb Wann? Wo? + order tip');
 ok(/class="wo-v"[^>]*>sitze/.test(r),'verb cell is highlighted');
 const subs=await pg.evaluate(()=>[grOrder('Er bleibt zu Hause, weil er krank ist.'),grOrder('Warum kommst du nicht?'),grOrder('Heute habe ich mich nicht rasiert.'),grOrder('Das ist wirklich ärgerlich!')]);
 ok(/END|very end/.test(subs[0]),'subordinate clause tip');ok(/W-question/.test(subs[1]),'W-question tip');ok(/Position 1/.test(subs[2]),'inversion tip');ok(subs[3]==='','exclamation: no tip');
 // appears on real cards: open a word's details
 await pg.evaluate(()=>{document.querySelector('[data-v=progress]').click()});await pg.waitForTimeout(400);
 await pg.evaluate(()=>{openPop(0)});await pg.waitForTimeout(500);
 const n=await pg.$$eval('.ex .wo',e=>e.length);ok(n>0,'tips render under example sentences ('+n+')');
 ok(await pg.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'no horizontal overflow');
 await pg.evaluate(()=>{const e=document.querySelector('.pop .ex');if(e)e.scrollIntoView()});await pg.screenshot({path:SHOTS+'/wordorder.png'});
 console.log(log.join('\n'));console.log('pageerrors:',errs.length?errs.join(';'):'none');await b.close();
})().catch(e=>{console.log(log.join('\n'));console.log('CRASH',e.message);process.exit(1)});
