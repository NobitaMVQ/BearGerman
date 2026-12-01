const {chromium}=require('playwright');const fs=require('fs'),path=require('path');const ROOT=process.argv[2],OUT=process.argv[3];
const CT={'.html':'text/html','.json':'application/json'};
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:1,colorScheme:'dark'});
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();await pg.goto('http://test.local/index.html#grammar');await pg.waitForSelector('#grRoot .g-sec');
 await pg.click('[data-gr=all][data-v="1"]');await pg.waitForTimeout(300);
 const n=await pg.$$eval('#grRoot .g-layer',l=>l.length);
 for(let i=0;i<n;i++){const el=(await pg.$$('#grRoot .g-layer'))[i];await el.screenshot({path:`${OUT}/gl${i+1}.png`})}
 const bad=await pg.$$eval('#grRoot .g-tw',w=>w.filter(x=>x.scrollWidth>x.clientWidth+1).map(x=>x.closest('.g-sec').dataset.topic));
 console.log('tables that scroll sideways:',JSON.stringify(bad));
 console.log('stacked tables:',await pg.$$eval('#grRoot table.g-stack',t=>t.map(x=>x.closest('.g-sec').dataset.topic).join(',')));
 await b.close()})();
