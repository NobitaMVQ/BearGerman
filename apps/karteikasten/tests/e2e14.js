const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2];
const CT={'.html':'text/html','.json':'application/json','.mp3':'audio/mpeg','.pdf':'application/pdf'};
const log=[];const ok=(c,m)=>log.push((c?'PASS ':'FAIL ')+m);
(async()=>{
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844}});
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://test.local/index.html#grammar');await pg.waitForSelector('#grRoot .g-sec');
 // 1. Perfekt drill: wrong answers on the Plusquamperfekt questions must link to the Plusquamperfekt topic
 await pg.click('#g-perfekt .g-sh');await pg.click('#g-perfekt [data-gr=drill]');await pg.waitForSelector('#g-perfekt .g-dq');
 const n=await pg.evaluate(()=>grState().items.length);
 for(let i=0;i<n;i++){const a=await pg.evaluate(()=>grState().items[grState().i].a);await pg.click('#g-perfekt .g-dopts button[data-k="'+((a+1)%3)+'"]');await pg.click('#g-perfekt [data-gr=dnext]')}
 const lis=await pg.$$eval('#g-perfekt .g-dmiss li',l=>l.map(x=>({t:x.querySelector('span').textContent,a:x.querySelector('a')?x.querySelector('a').textContent:null,topic:x.querySelector('a')?x.querySelector('a').dataset.t:null})));
 const nach=lis.find(x=>/Nachdem er gegessen/.test(x.t));
 ok(nach&&nach.topic==='plusquam','"Nachdem er gegessen hatte" links to the Plusquamperfekt topic: '+JSON.stringify(nach));
 ok(nach&&/Plusquamperfekt/.test(nach.a),'the link names the topic: '+(nach&&nach.a));
 const other=lis.filter(x=>x.topic===null).length;ok(other>=5,'ordinary Perfekt mistakes carry no extra link ('+other+')');
 await pg.click('#g-perfekt .g-dmiss a[data-t=plusquam]');await pg.waitForTimeout(600);
 ok(await pg.isVisible('#g-plusquam .g-sb2'),'the link opens the Plusquamperfekt topic');
 ok(/Plusquamperfekt/.test(await pg.textContent('#g-plusquam .g-sh-title')),'and that topic is the Plusquamperfekt one');
 // 2. original topics point to the new B1 topics
 const back=await pg.$$eval('#grRoot .g-see',e=>e.filter(x=>/B1 follow-up/.test(x.textContent)).length);ok(back>=15,'original topics have "B1 follow-up" links ('+back+')');
 await pg.click('#g-perfekt .g-sh');
 if(!(await pg.isVisible('#g-perfekt .g-sb2')))await pg.click('#g-perfekt .g-sh');
 await pg.click('#g-perfekt .g-see a[data-t=plusquam]');await pg.waitForTimeout(500);
 ok(await pg.isVisible('#g-plusquam .g-sb2'),'Perfekt → "Plusquamperfekt" follow-up link works');
 // 3. every internal link resolves
 const missing=await pg.evaluate(()=>[...document.querySelectorAll('#grRoot [data-t]')].map(a=>a.dataset.t).filter(t=>!document.getElementById('g-'+t)));
 ok(missing.length===0,'all grammar links resolve to a topic '+JSON.stringify(missing));
 // 4. mix link label shows the real topic name for an item with an override
 console.log(log.join('\n'));console.log('pageerrors:',errs.length?errs.join(';'):'none');await b.close();
})().catch(e=>{console.log(log.join('\n'));console.log('CRASH',e.message);process.exit(1)});
