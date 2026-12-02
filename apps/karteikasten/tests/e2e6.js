const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2];
const CT={'.html':'text/html','.json':'application/json','.mp3':'audio/mpeg','.pdf':'application/pdf'};
const data=(lv,p)=>JSON.parse(fs.readFileSync(path.join(ROOT,'exam',lv,p+'.json'),'utf8'));
const log=[];const ok=(c,m)=>log.push((c?'PASS ':'FAIL ')+m);
(async()=>{
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844}});
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://test.local/index.html#mock');await pg.waitForSelector('[data-act=start]:not([disabled])');
 // 1. fail Lesen 2 on purpose
 await pg.click('[data-act=mode][data-v=lesen2]');await pg.click('[data-act=start]');await pg.waitForSelector('#mkForm');
 const d1=await pg.evaluate(()=>JSON.parse(localStorage.getItem('telc-mock-v1-draft')).parts[0].item);
 const it=data('b1','lesen2').find(x=>x.id===d1);
 await pg.click('.mkbook');for(let q=0;q<it.questions.length;q++){const wrong=it.questions[q].options.find(o=>o.key!==it.questions[q].answer).key;
   await pg.evaluate(([q,v])=>document.querySelector('input[name="b'+q+'"][value="'+v+'"]').click(),[q,wrong])}await pg.click('#mkBook [data-act=bookx] >> nth=0')
 await pg.click('[data-act=finish]');await pg.waitForSelector('.mkscore');
 ok((await pg.textContent('.mkscore b'))==='0%','failed on purpose: 0%');
 ok(!!(await pg.$('[data-act=retryfail]')),'result offers "Retry the failed part(s)"');
 ok(!!(await pg.$('details.mkrv [data-act=retryone]')),'failed part has its own "Retry this part" button');
 // 2. setup lists it under Parts to retry
 await pg.click('[data-act=back]');await pg.waitForSelector('.mkprac');
 const weak=await pg.$$eval('.mkbox > .mkprac li',l=>l.map(x=>x.textContent.replace(/\s+/g,' ').trim()));
 ok(weak.length===1&&/Lesen 2/.test(weak[0])&&/last 0%/.test(weak[0]),'Parts to retry lists it: '+weak[0]);
 await pg.waitForTimeout(400);
 const title=await pg.$eval('.mkprac .mkt',e=>e.textContent);ok(title.length>1,'exercise title is shown: "'+title+'"');
 // history entry has the retake buttons
 await pg.click('[data-act=open]');
 ok(!!(await pg.$('.mkdet [data-act=retake]'))&&!!(await pg.$('.mkdet [data-act=retryfail]')),'history entry offers "Retake test" and "Retake failed parts"');
 // 3. retry it
 await pg.click('.mkprac [data-act=retryone]');await pg.waitForSelector('#mkForm');
 const d2=await pg.evaluate(()=>JSON.parse(localStorage.getItem('telc-mock-v1-draft')));
 ok(d2.parts.length===1&&d2.parts[0].item===d1&&d2.mode==='retake'&&d2.retakeOf,'retake uses the same exercise ('+d1+') and records what it retakes');
 await pg.click('.mkbook');ok((await pg.$$eval('#mkBook input:checked',x=>x.length))===0,'answers start empty');
 for(let q=0;q<it.questions.length;q++)await pg.evaluate(([q,v])=>document.querySelector('input[name="b'+q+'"][value="'+v+'"]').click(),[q,it.questions[q].answer]);await pg.click('#mkBook [data-act=bookx] >> nth=0');
 await pg.click('[data-act=finish]');await pg.waitForSelector('.mkscore');
 ok((await pg.textContent('.mkscore b'))==='100%','retake answered correctly: 100%');
 const txt=await pg.textContent('#mkRoot');ok(/Retake: last time on these parts you scored 0\/5/.test(txt)&&/now 5\/5/.test(txt),'result compares with the earlier try');
 // 4. nothing left to retry
 await pg.click('[data-act=back]');await pg.waitForSelector('.mkprac',{state:'attached'});
 ok(/Nothing to retry/.test(await pg.textContent('#mkRoot')),'after passing, "Parts to retry" is empty');
 const hist=await pg.$$eval('.mkhrow',r=>r.map(x=>x.textContent.replace(/\s+/g,' ').trim()));
 ok(hist.length===2&&hist.some(h=>/Retake/.test(h)),'history shows both tries, the second labelled Retake: '+JSON.stringify(hist.map(h=>h.slice(0,40))));
 await pg.click('details summary');ok((await pg.$$eval('details .mkprac li',l=>l.length))===1,'"All parts you have done" lists the exercise once');
 console.log(log.join('\n'));console.log('pageerrors:',errs.length?errs.join(';'):'none');await b.close();
})().catch(e=>{console.log(log.join('\n'));console.log('CRASH',e.message);process.exit(1)});
