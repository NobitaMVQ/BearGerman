const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2],SHOTS=process.argv[3];
const CT={'.html':'text/html','.json':'application/json','.mp3':'audio/mpeg','.pdf':'application/pdf'};
const log=[];const ok=(c,m)=>log.push((c?'PASS ':'FAIL ')+m);
(async()=>{
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,colorScheme:'dark'});
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto('http://test.local/index.html#mock');await pg.waitForSelector('[data-act=start]:not([disabled])');
 const start=async m=>{await pg.click('[data-act=mode][data-v='+m+']');await pg.click('[data-act=start]');await pg.waitForSelector('#mkForm .mkq, #mkForm .mkfs')};

 // ---- Lesen 1: sticky answer dock ----
 await start('lesen1');
 ok(await pg.isVisible('#mkDock'),'Lesen 1 has an answer dock');
 const n=await pg.$$eval('#mkDock .mkchip',x=>x.length);ok(n>=4,'dock has one numbered chip per text ('+n+')');
 await pg.evaluate(()=>window.scrollTo(0,document.body.scrollHeight/2));await pg.waitForTimeout(200);
 const top=await pg.$eval('#mkDock',e=>Math.round(e.getBoundingClientRect().top));ok(top>=0&&top<8,'dock stays pinned at the top while scrolling (top='+top+')');
 await pg.click('#mkDock .mkdt');await pg.waitForSelector('#mkDock .mkdp:not([hidden])');
 const opts=await pg.$$eval('#mkDock .mkdo',x=>x.length);ok(opts>=5,'the headline list opens inside the dock ('+opts+' rows)');
 await pg.click('#mkDock .mkdo[data-v="2"]');
 let c0=await pg.$eval('#mkDock .mkchip:nth-child(1) b',e=>e.textContent);ok(c0==='C','picking a headline in the dock answers text 1 (chip shows '+c0+')');
 ok(await pg.$eval('#mkDock .mkchip:nth-child(2)',e=>e.classList.contains('act')),'active number moves on to the next open text');
 await pg.click('#mkDock .mkdo[data-v="2"]');
 ok(await pg.$eval('#mkDock .mkchip:nth-child(2)',e=>e.classList.contains('dup'))&&await pg.$eval('#mkDock .mkchip:nth-child(1)',e=>e.classList.contains('dup')),'using the same headline twice marks both numbers');
 ok((await pg.$$eval('#mkForm .mkpb',x=>x.map(e=>e.textContent))).filter(t=>/Das Interesse|C/.test(t)).length>=1,'the box under the text shows the same choice');
 const d=await pg.evaluate(()=>JSON.parse(localStorage.getItem('telc-mock-v1-draft')||'{}'));ok(d.parts&&d.parts[0]&&Object.keys(d.parts[0].a||{}).length>=2,'answers are saved in the draft');
 await pg.click('#mkDock .mkchip:nth-child(4)');await pg.waitForTimeout(500);
 ok(await pg.$eval('#mkDock .mkchip:nth-child(4)',e=>e.classList.contains('act')),'tapping a number selects it');
 const at=await pg.$eval('#mkA3',e=>Math.round(e.getBoundingClientRect().top));ok(at>40&&at<260,'and scrolls that text into view below the dock (top='+at+')');
 await pg.screenshot({path:SHOTS+'/dock_l1.png'});
 ok(await pg.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'no horizontal overflow (Lesen 1)');
 await pg.click('[data-act=quit]');await pg.waitForSelector('[data-act=discard]');await pg.click('[data-act=discard]');

 // ---- Lesen 3 ----
 await start('lesen3');
 ok(await pg.isVisible('#mkDock'),'Lesen 3 has the dock');
 await pg.click('#mkDock .mkdt');
 const t3=await pg.$eval('#mkDock .mkdo',e=>e.textContent);ok(t3.length>20,'the dock lists the ads in full ('+t3.slice(0,40)+'…)');
 ok(await pg.$$eval('#mkDock .mkdo',x=>x.some(e=>/No ad fits/.test(e.textContent))),'with the X option');
 await pg.click('#mkDock .mkdo[data-v="x"]');
 ok(await pg.$eval('#mkDock .mkchip:nth-child(1) b',e=>e.textContent)==='X','choosing X in the dock works');
 await pg.screenshot({path:SHOTS+'/dock_l3.png'});
 await pg.click('[data-act=quit]');await pg.waitForSelector('[data-act=discard]');await pg.click('[data-act=discard]');

 // ---- Lesen 2: book button ----
 await start('lesen2');
 ok(await pg.isVisible('.mkbook'),'Lesen 2 shows the book button');
 await pg.evaluate(()=>window.scrollTo(0,600));await pg.waitForTimeout(200);
 const bt=await pg.$eval('.mkbook',e=>{const r=e.getBoundingClientRect();return [Math.round(r.top),Math.round(innerWidth-r.right)]});ok(bt[0]>=0&&bt[0]<20&&bt[1]<30,'the button stays at the top right while reading ('+bt+')');
 await pg.click('.mkbook');await pg.waitForSelector('#mkBook:not([hidden])');
 const qs=await pg.$$eval('#mkBook .mkfs',x=>x.length);ok(qs>=4,'the questions open over the text ('+qs+')');
 await pg.click('#mkBook .mkfs:nth-of-type(1) label:nth-of-type(2) input').catch(async()=>{await pg.click('#mkBook .mkfs >> nth=0 >> label >> nth=1')});
 ok(/1 of/.test(await pg.textContent('#mkBkN')),'answering there updates the count: '+await pg.textContent('#mkBkN'));
 ok(await pg.$eval('.mkbook i',e=>/^1\//.test(e.textContent)),'and the badge on the book');
 await pg.screenshot({path:SHOTS+'/book_open.png'});
 await pg.click('#mkBook [data-act=bookx] >> nth=0');
 ok(await pg.$eval('#mkBook',e=>e.hidden),'Back to the text closes the overlay');
 ok((await pg.$$eval('#mkForm input:checked',x=>x.length))===1,'the same answer is ticked in the page below the text');
 await pg.click('.mkbook');await pg.keyboard.press('Escape');ok(await pg.$eval('#mkBook',e=>e.hidden),'Escape closes it too');
 await pg.screenshot({path:SHOTS+'/book_closed.png'});
 console.log(log.join('\n'));console.log('pageerrors:',errs.length?errs.join(';'):'none');await b.close();
})().catch(e=>{console.log(log.join('\n'));console.log('CRASH',e.message);process.exit(1)});
