const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2],SHOTS=process.argv[3];
const CT={'.html':'text/html','.json':'application/json','.mp3':'audio/mpeg','.pdf':'application/pdf'};
const log=[];const ok=(c,m)=>log.push((c?'PASS ':'FAIL ')+m);
const wrong=n=>{const a={};for(let i=1;i<=n;i++)a[i]='zzz';return a};
const att=(id,ids)=>({kind:'mock',id,ts:Date.now()-86400000,lv:'b1',mode:'sprach1',i:0,done:1,score:0,max:10*ids.length,pct:0,
 parts:ids.map(i=>({p:'sprach1',secs:60,score:0,max:10,t:'x',item:i,a:wrong(10)}))});
(async()=>{
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,colorScheme:'dark'});
 const hist=[att('a1',['b1-sprach1-11','b1-sprach1-06','b1-sprach1-04']),att('a2',['b1-sprach1-01','b1-sprach1-02'])];
 await ctx.addInitScript(h=>{try{if(!localStorage.getItem('seeded')){localStorage.setItem('telc-mock-v1',JSON.stringify(h));localStorage.setItem('seeded','1')}}catch(e){}},hist);
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://test.local/index.html#mock');await pg.waitForSelector('.mkhist');
 await pg.waitForFunction(()=>{const e=document.getElementById('mkGram');return e&&!e.hidden&&e.querySelector('.mkgt')},null,{timeout:15000});
 const rows=await pg.$$eval('#mkGram .mkgt',r=>r.map(x=>x.textContent.replace(/\s+/g,' ').trim().slice(0,70)));
 ok(rows.length>=3&&rows.length<=6,'"Grammar to revise" lists weak topics: '+JSON.stringify(rows.slice(0,3)));
 ok(await pg.$$eval('#mkGram .mkgt b',b=>b.every(x=>/\d+ of \d+ right/.test(x.textContent))),'each row shows "x of y right"');
 ok(!/Vocabulary/.test(await pg.textContent('#mkGram')),'vocabulary gaps are not listed as a grammar topic');
 await pg.screenshot({path:SHOTS+'/weak-grammar.png'});
 // Revise opens the grammar topic
 const topic=await pg.$eval('#mkGram [data-act=gr]',x=>x.dataset.t);
 await pg.click('#mkGram [data-act=gr]');await pg.waitForSelector('#v-grammar:not([hidden])');await pg.waitForTimeout(600);
 ok((await pg.$$eval('#g-'+topic+' .g-sec.g-open, #g-'+topic+'.g-open',x=>x.length))>=1,'"Revise this topic" opens the grammar topic: '+topic);
 // result screen chips: do a Sprachbausteine 1 test and leave everything empty
 await pg.evaluate(()=>{location.hash='mock'});await pg.waitForSelector('[data-act=start]:not([disabled])');
 await pg.click('[data-act=mode][data-v=sprach1]');await pg.click('[data-act=start]');await pg.waitForSelector('#mkForm');
 await pg.click('[data-act=finish]');await pg.click('[data-act=finish]');await pg.waitForSelector('.mkscore');
 const chips=await pg.$$eval('.mkrv .grchip',c=>c.map(x=>x.textContent));
 ok(chips.length>=6,'wrong gaps show Revise chips ('+chips.length+'): '+JSON.stringify(chips.slice(0,3)));
 await pg.click('.mkrv .grchip');await pg.waitForSelector('#v-grammar:not([hidden])');await pg.waitForTimeout(600);
 ok(await pg.$$eval('#grRoot .g-sec.g-open',s=>s.length)>=1,'a chip opens its grammar topic');
 ok(await pg.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'no horizontal overflow');
 console.log(log.join('\n'));console.log('pageerrors:',errs.length?errs.join(';'):'none');await b.close();
})().catch(e=>{console.log(log.join('\n'));console.log('CRASH',e.message);process.exit(1)});
