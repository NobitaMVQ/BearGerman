const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2];
const CT={'.html':'text/html','.json':'application/json','.mp3':'audio/mpeg','.pdf':'application/pdf'};
(async()=>{
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844}});
 const draft={kind:'mock',id:'tdouble',ts:Date.now(),lv:'b2',mode:'sprach1',i:0,parts:[{p:'sprach1',item:'b2-sprach1-21',secs:0,a:{}}]};
 await ctx.addInitScript(d=>{try{localStorage.setItem('telc-mock-v1-draft',JSON.stringify(d))}catch(e){}},draft);
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://test.local/index.html#mock');await pg.waitForSelector('[data-act=resume]');await pg.click('[data-act=resume]');await pg.waitForSelector('.mkgap');
 const n=await pg.$$eval('.mkgap[data-n="4"]',g=>g.length);console.log('gap 4 appears',n,'times in the text');
 await pg.click('.mkgap[data-n="4"]');
 const labels=await pg.$$eval('#mkSheet .mkso[data-g=opt]',o=>o.map(x=>x.textContent));console.log('options:',JSON.stringify(labels));
 await pg.evaluate(()=>[...document.querySelectorAll('#mkSheet .mkso[data-g=opt]')].find(b=>b.dataset.v.includes('---')&&b.dataset.v.startsWith('sowohl')).click());
 const shown=await pg.$$eval('.mkgap[data-n="4"]',g=>g.map(x=>x.textContent));console.log('after choosing "sowohl … als auch", the two gaps read:',JSON.stringify(shown));
 console.log('pageerrors:',errs.length?errs.join(';'):'none');
 await b.close();
})().catch(e=>{console.log('CRASH',e.message);process.exit(1)});
