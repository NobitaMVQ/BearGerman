const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2],SHOTS=process.argv[3];
const CT={'.html':'text/html','.json':'application/json','.mp3':'audio/mpeg','.pdf':'application/pdf'};
const log=[];const ok=(c,m)=>log.push((c?'PASS ':'FAIL ')+m);
const mk=(i,pcts)=>{const parts=Object.keys(pcts).map(p=>({p,secs:60,score:pcts[p],max:10,t:'x',item:'i'+p}));
  const score=parts.reduce((s,x)=>s+x.score,0),max=parts.length*10;
  return {kind:'mock',id:'a'+i,ts:Date.now()-i*86400000,lv:'b1',mode:(i===1?'lesen2':'full'),i:0,parts,score,max,pct:Math.round(score/max*100),done:1}};
(async()=>{
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2});
 const hist=[mk(0,{lesen1:10,lesen2:9,lesen3:8}),mk(1,{lesen1:5,lesen2:5,lesen3:4}),mk(2,{lesen1:7,lesen2:8,lesen3:9})];
 await ctx.addInitScript(h=>{try{if(!localStorage.getItem('seeded')){localStorage.setItem('telc-mock-v1',JSON.stringify(h));localStorage.setItem('seeded','1')}}catch(e){}},hist);
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://test.local/index.html#mock');await pg.waitForSelector('.mktrend .mkbt');const fg=await pg.$$eval('.figs b',x=>x.map(e=>e.textContent));ok(JSON.stringify(fg)===JSON.stringify(['2','85%','90%','2/2']),'tiles count full tests only: '+fg);
 const avg=async()=>pg.$$eval('.mkbox > div .mkbr b',x=>x.map(e=>e.textContent));
 const all=await avg();
 ok((await pg.$$('.mktrend .mkbt')).length===3,'3 bars rendered');
 ok(/all 3 tests/.test(await pg.textContent('#mkRoot')),'header says all 3 tests');
 // bars oldest on the left: a2 (oldest) first
 await pg.locator('.mktrend .mkbt').nth(2).click(); // newest = a0 => 10,9,8 => 100,90,80
 const one=await avg();ok(JSON.stringify(one.slice(0,3))===JSON.stringify(['100%','90%','80%']),'click newest bar: averages = that test only '+one.slice(0,3));
 ok((await pg.getAttribute('.mktrend .mkbt:nth-child(3)','aria-pressed'))==='true','bar is marked selected');
 ok(/1 selected test/.test(await pg.textContent('#mkRoot')),'header says 1 selected test');
 await pg.locator('.mktrend .mkbt').nth(1).click(); // a1 => (5+10)/20 =75, (5+9)/20=70, (4+8)/20=60
 const two=await avg();ok(JSON.stringify(two.slice(0,3))===JSON.stringify(['75%','70%','60%']),'second bar adds to the filter '+two.slice(0,3));
 await pg.screenshot({path:SHOTS+'/xfilter.png'});
 await pg.locator('.mktrend .mkbt').nth(2).click();await pg.locator('.mktrend .mkbt').nth(1).click(); // deselect both
 const none=await avg();ok(JSON.stringify(none.slice(0,3))===JSON.stringify(all.slice(0,3)),'deselecting all returns to all tests');
 await pg.locator('.mktrend .mkbt').nth(0).click();await pg.click('[data-act=barclear]');
 ok(JSON.stringify((await avg()).slice(0,3))===JSON.stringify(all.slice(0,3)),'"Show all tests" clears the filter');
 ok(await pg.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'no horizontal overflow');
 console.log(log.join('\n'));console.log('pageerrors:',errs.length?errs.join(';'):'none');await b.close();
})().catch(e=>{console.log(log.join('\n'));console.log('CRASH',e.message);process.exit(1)});
