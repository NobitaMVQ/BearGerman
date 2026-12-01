const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2],SHOTS=process.argv[3];
const CT={'.html':'text/html','.json':'application/json','.mp3':'audio/mpeg','.pdf':'application/pdf'};
const log=[];const ok=(c,m)=>log.push((c?'PASS ':'FAIL ')+m);
const wrong=n=>{const a={};for(let i=1;i<=n;i++)a[i]='zzz';return a};
const att={kind:'mock',id:'a1',ts:Date.now()-86400000,lv:'b1',mode:'sprach1',i:0,done:1,score:0,max:30,pct:0,
 parts:['b1-sprach1-11','b1-sprach1-06','b1-sprach1-04'].map(i=>({p:'sprach1',secs:60,score:0,max:10,t:'x',item:i,a:wrong(10)}))};
(async()=>{
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,colorScheme:'dark'});
 await ctx.addInitScript(h=>{try{if(!localStorage.getItem('seeded')){localStorage.setItem('telc-mock-v1',JSON.stringify([h]));localStorage.setItem('seeded','1')}}catch(e){}},att);
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://test.local/index.html#grammar');await pg.waitForSelector('#grRoot .g-sec');
 const n=await pg.$$eval('#grRoot .g-dbtn[data-gr=drill]',x=>x.length);ok(n===26,'26 topics have a "Practise" button: '+n);
 // full drill on one topic, answering everything correctly via the data
 await pg.click('#g-conj-pairs .g-sh');await pg.click('#g-conj-pairs [data-gr=drill]');
 await pg.waitForSelector('#g-conj-pairs .g-dq');
 const total=await pg.evaluate(()=>grState().items.length);ok(total===7,'conj-pairs drill has 7 questions');
 let right=0;
 for(let i=0;i<total;i++){
   const ans=await pg.evaluate(()=>grState().items[grState().i].a);
   const pick=(i===0)?(ans+1)%3:ans; // get the first one wrong on purpose
   if(i!==0)right++;
   await pg.click('#g-conj-pairs .g-dopts button[data-k="'+pick+'"]');
   if(i===0){ok(await pg.isVisible('#g-conj-pairs .g-no'),'a wrong answer shows the explanation');ok(await pg.$$eval('#g-conj-pairs .g-dopts button.g-right',x=>x.length)===1,'the right option is highlighted')}
   await pg.click('#g-conj-pairs [data-gr=dnext]');
 }
 ok(/6 \/ 7/.test(await pg.textContent('#g-conj-pairs .g-dres')),'result shows 6 / 7: '+await pg.textContent('#g-conj-pairs .g-dres'));
 ok((await pg.$$('#g-conj-pairs .g-dmiss li')).length===1,'the one mistake is listed for review');
 ok(/Last 6\/7/.test(await pg.textContent('#g-conj-pairs .g-dscore')),'score is remembered: '+await pg.textContent('#g-conj-pairs .g-dscore'));
 await pg.reload();await pg.waitForSelector('#grRoot .g-sec');
 ok(/best 6\/7/.test(await pg.textContent('#g-conj-pairs .g-dscore')),'score survives a reload');
 // practise again then close
 await pg.click('#g-conj-pairs .g-sh');await pg.click('#g-conj-pairs [data-gr=drill]');await pg.waitForSelector('#g-conj-pairs .g-dq');
 ok(await pg.evaluate(()=>grState().i===0&&grState().ok===0),'practising again starts fresh');
 await pg.evaluate(()=>{document.querySelector('#g-conj-pairs [data-gr=dpick]').click()});
 // quick mix
 await pg.click('[data-gr=mix]');await pg.waitForSelector('#grMix .g-dq');
 ok(await pg.evaluate(()=>grState().id==='mix'&&grState().items.length===10),'quick mix = 10 questions');
 for(let i=0;i<10;i++){const k=await pg.evaluate(()=>grState().items[grState().i].a);await pg.click('#grMix .g-dopts button[data-k="'+((k+1)%3)+'"]');await pg.click('#grMix [data-gr=dnext]')}
 ok(/0 \/ 10/.test(await pg.textContent('#grMix .g-dres')),'quick mix result 0 / 10 when all wrong');
 ok((await pg.$$('#grMix .g-dmiss .g-dlink')).length===10,'each mix mistake links to its topic');
 await pg.click('#grMix .g-dmiss .g-dlink');await pg.waitForTimeout(500);
 ok(await pg.$$eval('#grRoot .g-sec.g-open',x=>x.length)>=1,'a mix link opens its topic');
 ok(await pg.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'no horizontal overflow');
 await pg.screenshot({path:SHOTS+'/drill-result.png'});
 // from the mock test: weak topics have a Practise button that starts the drill
 await pg.evaluate(()=>{location.hash='mock'});await pg.waitForFunction(()=>{const e=document.getElementById('mkGram');return e&&!e.hidden&&e.querySelector('[data-act=grpr]')},null,{timeout:15000});
 const t=await pg.$eval('#mkGram [data-act=grpr]',x=>x.dataset.t);
 await pg.click('#mkGram [data-act=grpr]');await pg.waitForSelector('#v-grammar:not([hidden])');await pg.waitForSelector('#g-'+t+' .g-dq',{timeout:8000});
 ok(true,'"Practise" in the weak-topics list opens and starts the drill: '+t);
 console.log(log.join('\n'));console.log('pageerrors:',errs.length?errs.join(';'):'none');await b.close();
})().catch(e=>{console.log(log.join('\n'));console.log('CRASH',e.message);process.exit(1)});
