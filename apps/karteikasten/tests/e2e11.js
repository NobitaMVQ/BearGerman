const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2],SHOTS=process.argv[3];
const CT={'.html':'text/html','.json':'application/json','.mp3':'audio/mpeg','.pdf':'application/pdf'};
const log=[];const ok=(c,m)=>log.push((c?'PASS ':'FAIL ')+m);
(async()=>{
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,colorScheme:'dark'});
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://test.local/index.html#grammar');await pg.waitForSelector('#grRoot .g-sec');
 ok(await pg.isVisible('#v-grammar'),'Grammar tab opens by hash');
 ok((await pg.$$('#grRoot .g-sec')).length===58,'58 topics rendered');
 ok((await pg.$$('#grRoot .g-layer')).length===8,'8 layers (the B1 topics sit inside the original layers)');
 ok(await pg.$$eval('#grRoot .g-sb2',x=>x.every(e=>e.classList.contains('g-hide'))),'all topics start collapsed');
 ok((await pg.textContent('#grCount')).startsWith('58'),'count line: '+await pg.textContent('#grCount'));
 ok(await pg.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'no horizontal overflow (grammar, 390px)');
 // expand one topic
 await pg.click('#g-verb-prep .g-sh');ok(await pg.isVisible('#g-verb-prep .g-sb2'),'tapping a topic header expands it');
 // level filter
 await pg.click('[data-gr=lv][data-v=b1]');
 const lv=await pg.$$eval('#grRoot .g-sec:not(.g-off)',s=>s.map(x=>x.dataset.lv));ok(lv.length>20&&lv.every(x=>x==='b1'),'B1 filter shows only B1 topics: '+lv.length);
 await pg.click('[data-gr=lv][data-v=all]');
 // search
 await pg.fill('#grQ','relative');
 const vis=await pg.$$eval('#grRoot .g-sec:not(.g-off)',s=>s.map(x=>x.dataset.topic));ok(vis.includes('rel-pron')&&vis.includes('rel-ext')&&vis.length<12,'search "relative" finds relative-pronoun topics: '+vis.join(','));
 await pg.fill('#grQ','');
 // cross link
 await pg.click('#g-verb-prep a[data-t=da-wo]');await pg.waitForTimeout(500);
 ok(await pg.isVisible('#g-da-wo .g-sb2'),'a "See also" link opens the linked topic');
 // programmatic deep link used by the mock test
 await pg.evaluate(()=>grOpen('conj-pairs'));await pg.waitForTimeout(500);
 ok(await pg.isVisible('#g-conj-pairs .g-sb2'),'grOpen() opens a topic');
 // rendering check: B1 table example
 const t=await pg.textContent('#g-conj-pairs');ok(/nicht nur/.test(t)&&/sondern auch/.test(t),'B1 content present');
 await pg.screenshot({path:SHOTS+'/grammar.png'});
 await pg.evaluate(()=>{location.hash='learn'});await pg.waitForTimeout(300);
 ok(!(await pg.isVisible('#v-grammar')),'other tabs hide Grammar');
 console.log(log.join('\n'));console.log('pageerrors:',errs.length?errs.join(';'):'none');await b.close();
})().catch(e=>{console.log(log.join('\n'));console.log('CRASH',e.message);process.exit(1)});
