const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2],SHOTS=process.argv[3];
const CT={'.html':'text/html','.json':'application/json','.mp3':'audio/mpeg','.pdf':'application/pdf'};
(async()=>{
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,colorScheme:'dark'});
 await ctx.addInitScript('try{localStorage.clear()}catch(e){}');
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();
 await pg.goto('http://test.local/index.html#mock');await pg.waitForSelector('[data-act=start]:not([disabled])');
 await pg.click('[data-act=mode][data-v=lesen2]');await pg.click('[data-act=start]');await pg.waitForSelector('.mkfs');
 await pg.locator('.mkfs').first().scrollIntoViewIfNeeded();
 await pg.evaluate(()=>window.scrollBy(0,-20));
 await pg.locator('.mkfs').nth(1).locator('label').nth(1).click();
 await pg.screenshot({path:SHOTS+'/mc-new.png'});
 await b.close();
})();
