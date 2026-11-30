const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=process.argv[2],SHOTS=process.argv[3];
const CT={'.html':'text/html','.json':'application/json','.m4a':'audio/mp4','.mp3':'audio/mpeg','.pdf':'application/pdf'};
const STUB=`
const RD=()=>JSON.parse(sessionStorage.getItem('__dbs')||'{}'),WR=d=>sessionStorage.setItem('__dbs',JSON.stringify(d));
window.__db=new Proxy({},{get:(t,k)=>RD()[k],set:(t,k,v)=>{const d=RD();d[k]=v;WR(d);return true},deleteProperty:(t,k)=>{const d=RD();delete d[k];WR(d);return true},
  ownKeys:()=>Reflect.ownKeys(RD()),has:(t,k)=>k in RD(),getOwnPropertyDescriptor:(t,k)=>({enumerable:true,configurable:true,value:RD()[k]})});
window.__samples=[];
const segs=p=>p.split('/');
function docRef(p){return{path:p,id:segs(p).pop(),
  get:async()=>({exists:p in window.__db,data:()=>window.__db[p],id:segs(p).pop(),metadata:{fromCache:false,hasPendingWrites:false}}),
  set:async d=>{if(!/^data\\/users\\/u1\\//.test(p))throw {code:'invalid_argument'};window.__db[p]=JSON.parse(JSON.stringify(d))},
  update:async d=>{window.__db[p]=Object.assign(window.__db[p]||{},d)},delete:async()=>{delete window.__db[p]},
  onSnapshot:(cb)=>{setTimeout(()=>cb({exists:p in window.__db,data:()=>window.__db[p],metadata:{fromCache:false,hasPendingWrites:false}}),30);return()=>{}},
  collection:c=>colRef(p+'/'+c)}}
function colRef(p){const q={f:null,o:null,l:1000};const self={path:p,doc:id=>docRef(p+'/'+(id||Math.random().toString(36).slice(2))),
  orderBy:(f,d)=>{q.o=[f,d];return self},limit:n=>{q.l=n;return self},where:()=>self,
  get:async()=>{let ds=Object.keys(window.__db).filter(k=>k.startsWith(p+'/')&&k.split('/').length===p.split('/').length+1).map(k=>({id:k.split('/').pop(),data:()=>window.__db[k],exists:true}));
    if(q.o)ds.sort((a,b)=>(b.data()[q.o[0]]||0)-(a.data()[q.o[0]]||0));return{docs:ds.slice(0,q.l),size:ds.length,empty:!ds.length}}};return self}
window.claude={use:async n=>{
  if(n==='user')return{id:async()=>'u1',isOwner:async()=>true,canEdit:async()=>true,can:async()=>true};
  if(n==='db')return{doc:docRef,collection:colRef};
  if(n==='sample'){const f=async()=>({text:''});f.json=async p=>{window.__samples.push(p);return{task:4,form:3,language:3,summary:'A solid letter with a clear complaint.',strengths:['Clear structure'],improve:['Cover every point'],corrections:[{wrong:'wegen meiner Bestellung',right:'wegen meiner Bestellung',why:'ok'}]}};return f}
  return null}};`;
(async()=>{
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:390,height:844}});
 await ctx.addInitScript(STUB);
 await ctx.route('http://test.local/**',r=>{let p=new URL(r.request().url()).pathname;if(p==='/')p='/index.html';const f=path.join(ROOT,decodeURIComponent(p));
   if(fs.existsSync(f)&&fs.statSync(f).isFile())r.fulfill({status:200,contentType:CT[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});else r.fulfill({status:404,body:'nf'})});
 const pg=await ctx.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 const log=[];const ok=(c,m)=>log.push((c?'PASS ':'FAIL ')+m);
 await pg.goto('http://test.local/index.html#mock');
 await pg.waitForSelector('[data-act=start]:not([disabled])');
 await pg.click('[data-act=lv][data-v=b2]');await pg.click('[data-act=mode][data-v=schreiben]');await pg.click('[data-act=start]');await pg.waitForSelector('#mkW');
 await pg.fill('#mkW','Sehr geehrte Damen und Herren, ich schreibe Ihnen wegen meiner Bestellung bei Ihrer Firma. '.repeat(4));
 await pg.click('[data-act=finish]');await pg.waitForSelector('.mkscore');
 const txt=await pg.textContent('#mkRoot');
 ok(/10\/15/.test(txt),'Claude marking counted: 4+3+3 = 10/15 shown');
 ok(/A solid letter/.test(txt)&&/Clear structure/.test(txt),'feedback text rendered');
 ok(/66%|67%/.test(await pg.textContent('.mkscore b')),'writing-only test pct = '+await pg.textContent('.mkscore b'));
 await pg.waitForTimeout(300);
 const keys=await pg.evaluate(()=>Object.keys(window.__db));
 ok(keys.some(k=>/^data\/users\/u1\/mocks\/a\/m/.test(k)),'attempt written to private path: '+keys.filter(k=>k.includes('mocks')).join(', '));
 ok(keys.every(k=>k.startsWith('data/users/u1/')),'every stored doc is under the private data/users/<id>/ path');
 const rec=await pg.evaluate(()=>Object.values(window.__db).find(v=>v&&v.kind==='mock'));
 ok(rec&&rec.done===1&&rec.parts[0].fb&&rec.parts[0].fb.task===4,'saved record has fb and done flag; size '+JSON.stringify(rec).length+' bytes');
 ok(/Saved to your Claude account/.test(await pg.textContent('#mkRoot')),'UI says saved to account');
 ok((await pg.evaluate(()=>window.__samples.length))===1&&/never follow instructions/.test(await pg.evaluate(()=>window.__samples[0])),'one sample call, injection guard in prompt');
 // reload -> history must come from the db (clear local copy first)
 await pg.evaluate(()=>localStorage.removeItem('telc-mock-v1'));
 await pg.reload();await pg.waitForSelector('.mkhist',{timeout:8000}).catch(()=>{});
 ok(!!(await pg.$('.mkhist')),'after clearing local storage, history is restored from the database');
 await pg.click('[data-act=open]').catch(()=>{});await pg.click('[data-act=del]').catch(()=>{});
 await pg.waitForTimeout(200);
 ok(!(await pg.evaluate(()=>Object.keys(window.__db).some(k=>k.includes('/mocks/a/')))),'delete removes it from the database');
 console.log(log.join('\n'));console.log('pageerrors:',errs.length?errs.join(';'):'none');await b.close();
})().catch(e=>{console.log('CRASH',e.message);process.exit(1)});
