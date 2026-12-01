const {chromium}=require('playwright');const fs=require('fs'),path=require('path');const ROOT=process.argv[2],OUT=process.argv[3];
const CT={'.html':'text/html','.json':'application/json'};
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1,colorScheme:'dark'});
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();await pg.goto('http://test.local/index.html#grammar');await pg.waitForSelector('#grRoot .g-sec');
 await pg.click('[data-gr=all][data-v="1"]');await pg.waitForTimeout(300);
 const order=await pg.$$eval('#g-verbs .g-sec',s=>s.map(x=>x.dataset.topic));console.log('layer 5 order:',order.join(' > '));
 for(const id of ['plusquam','konjunktiv','konj2-past']){const el=await pg.$('#g-'+id);await el.screenshot({path:`${OUT}/sec_${id}.png`})}
 await b.close()})();
