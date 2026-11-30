const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2];
const CT={'.html':'text/html','.json':'application/json','.mp3':'audio/mpeg','.pdf':'application/pdf'};
const BAD=['b1-lesen1-04','b1-lesen1-19','b2-lesen1-18','b2-lesen1-45','b2-lesen2-26'];
(async()=>{
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844}});
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();
 await pg.goto('http://test.local/index.html#mock');await pg.waitForSelector('[data-act=start]:not([disabled])');
 const seen={};
 for(const [lv,mode] of [['b1','lesen1'],['b2','lesen1'],['b2','lesen2']]){
   await pg.click(`[data-act=lv][data-v=${lv}]`);await pg.click(`[data-act=mode][data-v=${mode}]`);
   for(let i=0;i<40;i++){
     await pg.click('[data-act=start]');await pg.waitForSelector('#mkForm');
     const id=await pg.evaluate(()=>JSON.parse(localStorage.getItem('telc-mock-v1-draft')).parts[0].item);
     seen[id]=(seen[id]||0)+1;
     await pg.click('[data-act=quit]');await pg.waitForSelector('[data-act=discard]');await pg.click('[data-act=discard]');
   }
 }
 const hit=BAD.filter(x=>seen[x]);
 console.log('distinct items drawn:',Object.keys(seen).length,'| damaged items drawn:',hit.length?hit.join(','):'none');
 await b.close();
})().catch(e=>{console.log('CRASH',e.message);process.exit(1)});
