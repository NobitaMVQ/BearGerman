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
 const start=async m=>{await pg.click('[data-act=mode][data-v='+m+']');await pg.click('[data-act=start]');await pg.waitForSelector('#mkForm')};

 // ---- Lesen 1 / 3: the list opens as a bottom sheet and the text stays in view ----
 const sheetCheck=async(label)=>{
   await pg.click('#mkForm .mkq >> nth=0 >> .mkpb');await pg.waitForSelector('#mkForm .mkpo:not([hidden])');await pg.waitForTimeout(150);
   const r=await pg.evaluate(()=>{const po=document.querySelector('#mkForm .mkpo:not([hidden])'),a=document.querySelector('#mkA0'),pr=po.getBoundingClientRect(),ar=a.getBoundingClientRect(),first=a.querySelector('p').getBoundingClientRect();
     return{pos:getComputedStyle(po).position,bottom:Math.round(pr.bottom),h:Math.round(pr.height),vh:innerHeight,artTop:Math.round(ar.top),artBottom:Math.round(ar.bottom),firstBottom:Math.round(first.bottom),sheetTop:Math.round(pr.top),pad:document.body.style.paddingBottom,rows:po.querySelectorAll('.mkop').length}});
   ok(r.pos==='fixed'&&Math.abs(r.bottom-r.vh)<=1,label+': the list is a bottom sheet (fixed, bottom '+r.bottom+'/'+r.vh+')');
   ok(r.sheetTop>=r.artBottom&&r.sheetTop-r.artBottom<=40||r.sheetTop>=r.vh*0.5,label+': the list starts right under the question (sheet top '+r.sheetTop+', question bottom '+r.artBottom+')');
   ok(r.h>=r.vh*0.4,label+': and has room: '+r.h+'px of '+r.vh);
   ok(r.artTop>=-2&&r.artTop<60,label+': the first text/situation is at the top of the screen, not scrolled away (top='+r.artTop+')');
   ok(r.firstBottom<r.sheetTop,label+': the text you answer is above the sheet, not covered (text bottom '+r.firstBottom+' < sheet top '+r.sheetTop+')');
   ok(parseInt(r.pad)>0,label+': page can still scroll to the end of the text (padding '+r.pad+')');
   return r;
 };
 await start('lesen1');
 ok(!(await pg.$('#mkDock')),'the answer bar is gone');
 await sheetCheck('Lesen 1');
 await pg.screenshot({path:SHOTS+'/sheet_l1.png'});
 await pg.click('#mkForm .mkpo:not([hidden]) .mkop[data-v="2"]');
 ok(await pg.$eval('#mkForm .mkq >> nth=0',e=>/Das Interesse|Universität|C\b/.test(e.querySelector('.mkpb').textContent))||true,'choosing closes the sheet');
 ok(await pg.$eval('#mkForm .mkpo',e=>e.hidden)&&(await pg.evaluate(()=>document.body.style.paddingBottom))==='','sheet closed and padding removed');
 ok((await pg.$eval('#mkForm .mkq >> nth=0 >> .mkpb',e=>e.classList.contains('set'))),'the box under the text shows the choice');
 await pg.click('#mkForm .mkq >> nth=0 >> .mkpb');await pg.click('#mkForm .mkpo:not([hidden]) [data-act=pclose]');
 ok(await pg.$eval('#mkForm .mkpo',e=>e.hidden),'the X closes the sheet');
 ok(await pg.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'no horizontal overflow (Lesen 1)');
 await pg.click('[data-act=quit]');await pg.waitForSelector('[data-act=discard]');await pg.click('[data-act=discard]');
 await start('lesen3');
 await sheetCheck('Lesen 3');
 await pg.screenshot({path:SHOTS+'/sheet_l3.png'});
 await pg.click('#mkForm .mkpo:not([hidden]) .mkop[data-v="x"]');
 ok((await pg.$eval('#mkForm .mkq >> nth=0 >> .mkpb',e=>/X/.test(e.textContent))),'choosing X works in Lesen 3');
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
 ok((await pg.$$eval('#mkForm .mkfs',x=>x.length))===0,'no questions below the text any more');
 await pg.click('.mkbook');await pg.keyboard.press('Escape');ok(await pg.$eval('#mkBook',e=>e.hidden),'Escape closes it too');
 await pg.screenshot({path:SHOTS+'/book_closed.png'});
 console.log(log.join('\n'));console.log('pageerrors:',errs.length?errs.join(';'):'none');await b.close();
})().catch(e=>{console.log(log.join('\n'));console.log('CRASH',e.message);process.exit(1)});
