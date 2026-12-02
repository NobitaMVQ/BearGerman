const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2],SHOTS=process.argv[3];
const CT={'.html':'text/html','.json':'application/json','.mp3':'audio/mpeg','.pdf':'application/pdf'};
const log=[];const ok=(c,m)=>log.push((c?'PASS ':'FAIL ')+m);
(async()=>{
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,colorScheme:'dark'});
 // a fake "sample" capability: records the prompt and answers like a B1 examiner
 await ctx.addInitScript(()=>{window.__prompts=[];window.claude={use:n=>n==='sample'?Promise.resolve({json:async p=>{window.__prompts.push(p);return{covered:3,communication:'B',form:'C',summary:'You covered three points. The text is clear.',strengths:['Clear greeting'],improve:['Cover the fourth point'],corrections:[{wrong:'ich komme gerne',right:'Ich komme gern',why:'capital letter at the start'}]}}}):Promise.resolve(null)}});
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://test.local/index.html#mock');await pg.waitForSelector('[data-act=start]:not([disabled])');
 await pg.click('[data-act=mode][data-v=schreiben]');await pg.waitForSelector('#mkLib .mklib li');
 await pg.click('#mkLib .mklib li:nth-child(1) button');await pg.waitForSelector('#mkW');
 ok(/telc sets no word count, about 100 is plenty/.test(await pg.textContent('#mkWc')),'counter: '+await pg.textContent('#mkWc'));
 ok(/keine feste Wortzahl|etwa 100 Wörter/.test(await pg.textContent('#mkForm')),'the task says telc sets no fixed word count');
 await pg.fill('#mkW','Liebe Petra, danke für deine E-Mail. Ich komme gerne nach Deutschland, weil ich die Sprache üben möchte. Ich reise mit dem Zug. '.repeat(2));
 await pg.click('[data-act=finish]');
 await pg.waitForSelector('.mkscore',{timeout:15000});
 const prompts=await pg.evaluate(()=>window.__prompts);
 ok(prompts.length===1&&/telc Deutsch B1 examiners/.test(prompts[0])&&/4 Leitpunkte/.test(prompts[0]),'the marking prompt uses the telc B1 criteria');
 ok(!/Minimum length/.test(prompts[0])&&/no fixed word count/.test(prompts[0]),'and does not demand a minimum length');
 const t=await pg.textContent('#mkRoot');
 ok(/7\/15 · 21\/45 telc points/.test(t),'3 points covered (B = 3), communication B (3), form C (1): 7/15 = 21/45 telc points');
 ok(/Points covered: 3 of 4/.test(t)&&/Formal correctness/.test(t)&&/Communication/.test(t),'the review shows the telc criteria names and points covered');
 ok(/Ich komme gern/.test(t),'corrections are shown');
 await pg.screenshot({path:SHOTS+'/b1_marking.png'});
 console.log(log.join('\n'));console.log('pageerrors:',errs.length?errs.join(';'):'none');await b.close();
})().catch(e=>{console.log(log.join('\n'));console.log('CRASH',e.message);process.exit(1)});
