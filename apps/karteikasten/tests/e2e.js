const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2],SHOTS=process.argv[3];
const CT={'.html':'text/html','.json':'application/json','.m4a':'audio/mp4','.mp3':'audio/mpeg','.pdf':'application/pdf'};
const log=[],errs=[];
(async()=>{
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1});
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();
 pg.on('console',m=>{if(m.type()==='error')errs.push('console: '+m.text())});pg.on('pageerror',e=>errs.push('pageerror: '+e.message));
 const ok=(c,m)=>{log.push((c?'PASS ':'FAIL ')+m)};
 await pg.goto('http://test.local/index.html#mock');
 await pg.waitForSelector('#mkRoot [data-act=start]:not([disabled])',{timeout:15000});
 ok(true,'setup renders, Start enabled');
 ok(await pg.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'no horizontal overflow (setup, 390px)');
 await pg.screenshot({path:SHOTS+'/1-setup.png'});
 const plan=await pg.$$eval('.mkplan li',l=>l.map(x=>x.textContent));ok(plan.length===7,'B1 plan has 6 parts + total: '+plan.join(' | '));
 // ---- B1 full test
 await pg.click('[data-act=start]');await pg.waitForSelector('#mkForm');
 const steps=await pg.$$eval('.mkstep',s=>s.map(x=>x.textContent));ok(steps.length===6,'B1 run has 6 parts (incl. Schreiben): '+steps.join(', '));
 let n=0;
 for(let i=0;i<6;i++){
   if(i===5){await pg.waitForSelector('#mkW');ok(/no word count, about 100/.test(await pg.textContent('#mkWc')),'B1 Schreiben shows no fixed minimum: '+await pg.textContent('#mkWc'));await pg.fill('#mkW','Liebe Petra, ich freue mich sehr über deine Nachricht und komme gern. '.repeat(3));break}
   const sel=await pg.$$('#mkForm select[data-key]');
   for(const s of sel){const o=await s.$$eval('option',o=>o.map(x=>x.value).filter(Boolean));if(o.length){await s.selectOption(o[(n++)%o.length]);}}
   const picks=await pg.$$('#mkForm .mkpick');
   for(const pk of picks){await (await pk.$('.mkpb')).click();const os=await pk.$$('.mkop:not(.clr)');await os[(n++)%os.length].click()}
   if(picks.length&&i===0){ok((await pg.$$eval('.mkpick .mkpb.set',x=>x.length))===picks.length,'every picker shows its chosen headline');const lab=await pg.$eval('.mkpick .mkpl',x=>x.textContent);ok(lab.length>12,'picker button shows full text: '+lab.slice(0,60))}
   const gapNs=await pg.$$eval('#mkForm .mkgap',g=>[...new Set(g.map(x=>x.dataset.n))]);
   for(const gn of gapNs){await pg.click('#mkForm .mkgap[data-n="'+gn+'"]');await pg.waitForSelector('#mkSheet:not([hidden])');const os=await pg.$$('#mkSheet .mkso[data-g=opt]');await os[(n++)%os.length].click()}
   if(gapNs.length&&i===3){ok(await pg.$$eval('#mkForm .mkfs',f=>f.length)===0,'no option lists below the cloze text');ok(await pg.$$eval('#mkSheet',s=>s[0].hidden),'sheet closes after choosing')}
   if(await pg.$('.mkbook')){await pg.click('.mkbook');const rad=await pg.$$eval('#mkBook .mkfs',fs=>fs.length);for(let k=0;k<rad;k++){await pg.locator('#mkBook .mkfs').nth(k).locator('input[type=radio]').first().check()}await pg.click('#mkBook [data-act=bookx] >> nth=0')}
   else{const rad=await pg.$$eval('#mkForm .mkfs',fs=>fs.length);
   for(let k=0;k<rad;k++){await pg.locator('#mkForm .mkfs').nth(k).locator('input[type=radio]').first().check()}}
   if(i===0)await pg.screenshot({path:SHOTS+'/2-run-lesen1.png'});
   if(i===3)await pg.screenshot({path:SHOTS+'/3-run-sprach1.png'});
   const gaps=await pg.$$eval('.mkgap.on',g=>g.length);if(i>=3)ok(gaps>0,'part '+(i+1)+': gaps fill in ('+gaps+')');
   if(i<5)await pg.click('[data-act=next]');
 }
 ok(await pg.evaluate(()=>!!localStorage.getItem('telc-mock-v1-draft')),'draft saved while answering');
 await pg.click('[data-act=finish]');await pg.waitForSelector('.mkscore');
 const pct=await pg.textContent('.mkscore b');ok(/^\d+%$/.test(pct),'result shows score '+pct);
 const rows=await pg.$$eval('.mkrw',r=>r.length);ok(rows>=25,'review lists '+rows+' answers');
 ok(await pg.evaluate(()=>!localStorage.getItem('telc-mock-v1-draft')),'draft cleared after finishing');
 const hist=await pg.evaluate(()=>JSON.parse(localStorage.getItem('telc-mock-v1')));ok(hist.length===1&&hist[0].done===1&&hist[0].parts.length===6,'attempt saved locally: '+hist[0].score+'/'+hist[0].max);
 const words=await pg.$$eval('.mkwl li',l=>l.length);ok(words>0,'vocabulary link lists '+words+' words');
 await pg.screenshot({path:SHOTS+'/4-result.png'});
 if(words>0){const before=await pg.evaluate(()=>document.querySelector('#kDue').textContent);await pg.click('[data-act=addw]');const after=await pg.evaluate(()=>document.querySelector('#kDue').textContent);ok(+after===+before+1,'Add to review makes a card due: due '+before+' -> '+after)}
 ok(await pg.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'no horizontal overflow (result)');
 await pg.click('[data-act=back]');await pg.waitForSelector('.mkhist');
 ok((await pg.$$eval('.mkhist>li',l=>l.length))===1,'history lists the attempt');
 await pg.click('[data-act=open]');await pg.click('[data-act=review]');await pg.waitForSelector('.mkscore');ok(true,'history review reopens the attempt');
 await pg.click('[data-act=back]');
 // ---- B2 with hören + schreiben, leave + resume
 await pg.click('[data-act=lv][data-v=b2]');
 const plan2=await pg.$$eval('.mkplan li',l=>l.length);ok(plan2===8,'B2 plan has 7 parts + total');
 await pg.click('[data-act=start]');await pg.waitForSelector('#mkForm');
 ok((await pg.$$eval('.mkstep',s=>s.length))===7,'B2 run has 7 parts');
 await pg.click('.mkstep:nth-child(6)');await pg.waitForSelector('audio');
 const au=await pg.$$eval('audio',a=>a.map(x=>x.getAttribute('src')));ok(au.length===3&&au.every(s=>s.startsWith('exam/audio/')),'Hören shows 3 recordings: '+au.join(', '));
 for(const a of au){const r=await pg.evaluate(async u=>{const x=await fetch(u);return x.status+' '+x.headers.get('content-type')},a);ok(/^200 audio/.test(r),'audio serves: '+a+' '+r)}
 await pg.locator('#mkForm input[type=radio]').first().check();
 await pg.click('.mkstep:nth-child(7)');await pg.waitForSelector('#mkW');
 await pg.fill('#mkW','Sehr geehrte Damen und Herren, ich schreibe Ihnen wegen meiner Bestellung. '.repeat(3));
 ok((await pg.textContent('#mkWc')).startsWith('33'),'word counter: '+await pg.textContent('#mkWc'));
 await pg.screenshot({path:SHOTS+'/5-run-schreiben.png'});
 await pg.click('[data-act=quit]');await pg.waitForSelector('[data-act=resume]');ok(true,'leave keeps an unfinished-test banner');
 await pg.reload();await pg.waitForSelector('[data-act=resume]');await pg.click('[data-act=resume]');await pg.waitForSelector('#mkForm');
 ok((await pg.$$eval('.mkstep',s=>s.length))===7,'resume after reload restores the B2 test');
 await pg.click('.mkstep:nth-child(7)');ok((await pg.inputValue('#mkW')).length>50,'resume restores the writing text');
 await pg.click('[data-act=finish]');
 const note=await pg.textContent('.mknote');ok(/still empty/.test(note||''),'finish warns about empty questions: '+(note||'').slice(0,60));
 await pg.click('[data-act=finish]');await pg.waitForSelector('.mkscore');
 ok(/not marked|not counted/.test(await pg.textContent('#mkRoot')),'writing is left unmarked without Claude');
 const h2=await pg.evaluate(()=>JSON.parse(localStorage.getItem('telc-mock-v1')));ok(h2.length===2,'two attempts stored');
 await pg.emulateMedia({colorScheme:'dark'});await pg.screenshot({path:SHOTS+'/6-result-dark.png'});
 console.log(log.join('\n'));console.log('\nERRORS:',errs.length?errs.join('\n'):'none');
 await b.close();
})().catch(e=>{console.log(log.join('\n'));console.log('TEST CRASH',e.message);process.exit(1)});
