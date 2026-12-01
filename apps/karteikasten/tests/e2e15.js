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
 await pg.waitForFunction(()=>typeof ggPool==='function'&&ggPool('ALL').length>500,null,{timeout:20000});
 // how good are the clues on the real word list?
 const stat=await pg.evaluate(()=>{const o={n:0,covered:0,right:0,byLabel:{},sure:{n:0,right:0},tend:{n:0,right:0},byLevel:{}};
   ggPool('ALL').forEach(v=>{o.n++;const r=ggRuleFor(v.w);if(!r)return;o.covered++;const okk=r.art===gender(v);if(okk)o.right++;
     const L=o.byLabel[r.label]||(o.byLabel[r.label]=[0,0]);L[1]++;if(okk)L[0]++;const S=r.strength==='sure'?o.sure:o.tend;S.n++;if(okk)S.right++});
   Object.keys(o.byLabel).forEach(k=>{});return o});
 console.log('nouns',stat.n,'with a clue',stat.covered,'('+Math.round(stat.covered/stat.n*100)+'%)','clue right',stat.right,'('+Math.round(stat.right/stat.covered*100)+'%)');
 console.log('reliable clues:',stat.sure.right+'/'+stat.sure.n,Math.round(stat.sure.right/stat.sure.n*100)+'%','| tendencies:',stat.tend.right+'/'+stat.tend.n,Math.round(stat.tend.right/stat.tend.n*100)+'%');
 console.log('by clue:',Object.entries(stat.byLabel).sort((a,b)=>b[1][1]-a[1][1]).map(([k,v])=>`${k} ${v[0]}/${v[1]}`).join(' | '));
 ok(stat.n>900,'trainer pool uses the whole Wortschatz list ('+stat.n+' nouns)');
 // open the trainer
 await pg.click('[data-gr=gen]');await pg.waitForSelector('#grGen .g-glv');
 ok(await pg.isVisible('#grGen'),'Gender trainer opens from the toolbar');
 ok((await pg.$$('#grGen .g-glv button')).length>=3,'level chips: all levels + each loaded level');
 await pg.click('#grGen [data-gr=gstart]');await pg.waitForSelector('#grGen .g-gart');
 ok((await pg.$$('#grGen .g-gart button')).length===3,'der / die / das buttons');
 const asked=[];let wrongFirst=[];
 for(let i=0;i<10;i++){
   const noun=await pg.$eval('#grGen .g-dq',e=>e.textContent.replace('___','').trim());asked.push(noun);
   const art=await pg.evaluate(n=>{const v=ggPool('ALL').find(x=>x.w===n);return v?gender(v):null},noun);
   const pick=i<3?['der','die','das'].find(a=>a!==art):art;if(i<3)wrongFirst.push(noun);
   await pg.click('#grGen .g-gart button[data-a="'+pick+'"]');
   const fb=await pg.textContent('#grGen .g-dfb');
   if(i===0)ok(/Not quite/.test(fb)&&/(Clue|Exception|No simple clue)/.test(fb),'feedback names the clue or says there is none: '+fb.replace(/\s+/g,' ').slice(0,110));
   await pg.click('#grGen [data-gr=gnext]');
 }
 ok(/7 \/ 10/.test(await pg.textContent('#grGen .g-dres')),'result: 7 / 10 (3 wrong on purpose)');
 ok((await pg.$$('#grGen .g-dmiss li')).length===3,'the 3 mistakes are listed with their rule');
 const st=await pg.evaluate(()=>JSON.parse(localStorage.getItem('telc-gender-v1')));
 ok(st.rounds===1&&Object.keys(st.words).length===10,'answers are saved (10 words, 1 round)');
 // weak words come back first
 await pg.click('#grGen [data-gr=gstart]');await pg.waitForSelector('#grGen .g-gart');
 const second=[];for(let i=0;i<10;i++){second.push(await pg.$eval('#grGen .g-dq',e=>e.textContent.replace('___','').trim()));
   const art=await pg.evaluate(n=>{const v=ggPool('ALL').find(x=>x.w===n);return v?gender(v):'der'},second[i]);await pg.click('#grGen .g-gart button[data-a="'+art+'"]');await pg.click('#grGen [data-gr=gnext]')}
 const back=wrongFirst.filter(w=>second.includes(w)).length;ok(back===3,'the 3 words you got wrong come back in the next round ('+back+'/3)');
 ok(/10 \/ 10/.test(await pg.textContent('#grGen .g-dres')),'perfect round when every answer is right');
 await pg.click('#grGen [data-gr=gmenu]');await pg.waitForSelector('#grGen .g-glv');
 ok((await pg.textContent('#grGen')).includes('2 rounds'),'start screen counts rounds');
 ok(await pg.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'no horizontal overflow');
 await pg.screenshot({path:SHOTS+'/gender-trainer.png'});
 // also reachable from the gender topic
 await pg.click('#grGen [data-gr=dclose]');await pg.click('#g-gender .g-sh');await pg.click('#g-gender [data-gr=gen]');await pg.waitForSelector('#grGen .g-glv');
 ok(await pg.isVisible('#grGen'),'the gender topic has its own button for the trainer');
 console.log(log.join('\n'));console.log('pageerrors:',errs.length?errs.join(';'):'none');await b.close();
})().catch(e=>{console.log(log.join('\n'));console.log('CRASH',e.message);process.exit(1)});
