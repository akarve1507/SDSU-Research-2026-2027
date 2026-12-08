// Browser test of the DiMo Lab talk (5-chapter scroll story): screenshots, console errors, controls.
// Usage from the repo root: NODE_PATH=$(npm root -g) node tools/test_presentation.js [path/to/index.html]
const path=require('path');
const PAGE=process.argv[2]||path.join(__dirname,'..','presentations','2026-12-dimo-lab-talk','index.html');
const { chromium } = require('playwright');
(async()=>{
 const b=await chromium.launch();const errs=[];
 for(const [name,vp] of [['laptop',{width:1440,height:900}],['small',{width:1280,height:720}],['phone',{width:390,height:844}]]){
  const p=await b.newPage({viewport:vp});p.on('pageerror',e=>errs.push(name+': '+e.message));p.on('console',m=>{if(m.type()==='error')errs.push(name+' console: '+m.text())});
  await p.goto('file://'+path.resolve(PAGE));await p.waitForTimeout(1500);
  for(const c of ['c1','c2','c3','c4','c5']){
   await p.evaluate(id=>document.getElementById(id).scrollIntoView({block:'start'}),c);await p.waitForTimeout(c==='c2'?6000:c==='c3'?2500:1500);
   if(c==='c4'&&name==='laptop'){await p.click('#mqRand');await p.waitForTimeout(9000)}
   await p.screenshot({path:`/tmp/talk_shot_${name}_${c}.png`});
   const over=await p.evaluate(id=>{const s=document.getElementById(id);return {h:s.scrollHeight,vh:innerHeight,wide:document.documentElement.scrollWidth>innerWidth}},c);
   console.log(name,c,JSON.stringify(over));
  }
  if(name==='laptop'){console.log('active chap:',await p.evaluate(()=>document.querySelector('#chaps a[aria-current=true]').textContent));
   console.log('cov:',await p.textContent('#covLive'));console.log('mq:',await p.textContent('#mqRandLab'),await p.textContent('#mqDet'));
   await p.evaluate(()=>scrollTo(0,0));await p.waitForTimeout(500);await p.keyboard.press('Space');await p.waitForTimeout(1500);
   console.log('after space:',await p.evaluate(()=>document.querySelector('#chaps a[aria-current=true]').textContent));
   await p.keyboard.press('n');await p.waitForTimeout(300);console.log('notes shown:',await p.evaluate(()=>!document.getElementById('notes').hidden&&document.getElementById('notes').textContent.slice(0,40)));
   await p.fill('#tSlider','15');await p.dispatchEvent('#tSlider','input');console.log('rates at 15:',await p.textContent('#rEgg'),await p.textContent('#rGrow'),await p.textContent('#rLife'));}
  await p.close()}
 console.log('ERRORS:',errs.length?errs:'none');await b.close()})();
