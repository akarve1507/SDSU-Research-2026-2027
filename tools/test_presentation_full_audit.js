// Full audit: goes through EVERY build step of all 5 slides with the clicker at laptop and small-laptop size; reports anything cut off and any errors; screenshots to /tmp/audit_*. Usage: NODE_PATH=$(npm root -g) node tools/test_presentation_full_audit.js presentations/2026-12-dimo-lab-talk/index.html
const path=require('path');const { chromium } = require('playwright');
const STEPS={1:1,2:4,3:5,4:5,5:4};
(async()=>{const b=await chromium.launch();const errs=[];
 for(const [n,vp] of [['laptop',{width:1440,height:900}],['small',{width:1280,height:720}]]){
  const p=await b.newPage({viewport:vp});p.on('pageerror',e=>errs.push(n+': '+e.message));p.on('console',m=>{if(m.type()==='error')errs.push(n+' console: '+m.text())});
  await p.goto('file://'+path.resolve(process.argv[2]));await p.waitForTimeout(2500);
  for(let sl=1;sl<=5;sl++){for(let st=1;st<=STEPS[sl];st++){
    if(!(sl===1&&st===1))await p.keyboard.press('PageDown');
    await p.waitForTimeout(sl===2&&st===4?7000:2600);
    const r=await p.evaluate(()=>{const c=document.querySelector('.ch.on');const vis=e=>{const s=getComputedStyle(e);return s.visibility!=='hidden'&&s.display!=='none'};
      const over=[];c.querySelectorAll('h1,h2,p,li,span,b,.st,canvas,svg').forEach(e=>{const r=e.getBoundingClientRect();if(vis(e)&&r.width>0&&(r.right>innerWidth+1||r.bottom>innerHeight+1))over.push(e.tagName+':'+(e.textContent||'').slice(0,30))});
      return {id:c.id,scroll:c.scrollHeight>c.clientHeight+2,off:over.slice(0,3)}});
    await p.screenshot({path:`/tmp/audit_${n}_s${sl}_${st}.png`});
    if(r.scroll||r.off.length)console.log('ISSUE',n,sl,st,JSON.stringify(r));
  }}
  await p.close()}
 console.log('ERRORS:',errs.length?errs:'none');await b.close()})();
