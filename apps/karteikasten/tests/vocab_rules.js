const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2];
const CT={'.html':'text/html','.json':'application/json','.mp3':'audio/mpeg','.pdf':'application/pdf'};
const DAY=86400000;
async function run(label,state,wait){
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844}});
 await ctx.addInitScript(([k,s])=>{try{localStorage.setItem(k,JSON.stringify(s))}catch(e){}},['b1-wortschatz-v1',state]);
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();await pg.goto('http://test.local/index.html#learn');
 await pg.waitForFunction(()=>document.querySelector('#modes button b'),null,{timeout:15000});
 await pg.waitForTimeout(500);
 const modes=await pg.$$eval('#modes button',b=>b.map(x=>x.textContent));
 const kdue=await pg.textContent('#kDue');
 console.log(label.padEnd(58),'| due KPI',kdue,'| modes',JSON.stringify(modes));
 await b.close();
}
(async()=>{
 const off=new Date().getTimezoneOffset();const t=Math.floor((Date.now()-off*60000)/DAY);
 const mk=(n,due0,ivl)=>{const c={};for(let i=0;i<n;i++)c[i]=[due0,ivl,250,1,0];return c};
 const base=(c,s)=>({c,d:{},s:Object.assign({newPerDay:15,lang:'en',dir:'de',auto:true,mode:'plan',level:'A1',les:{}},s||{}),ts:0});
 for(const lv of ['A1','A2','B1','ALL']){
   await run('level '+lv+': 20 cards due YESTERDAY (indices 0-19)',base(mk(20,t-1,1),{level:lv}));
 }
 await run('level ALL: 20 due yesterday + lesson filter on',base(mk(20,t-1,1),{level:'B1',les:{B1:[1]}}));
 await run('level ALL: 20 due tomorrow (control)',base(mk(20,t+1,1),{level:'ALL'}));
})().catch(e=>{console.log('CRASH',e.message);process.exit(1)});
