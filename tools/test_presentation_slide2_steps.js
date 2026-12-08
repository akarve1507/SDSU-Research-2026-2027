// Screenshots slide 2 at each of its 4 steps (laptop + small). Usage: NODE_PATH=$(npm root -g) node tools/test_presentation_slide2_steps.js presentations/2026-12-dimo-lab-talk/index.html
const path=require('path');const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const errs=[];for(const [n,vp] of [['laptop',{width:1440,height:900}],['small',{width:1280,height:720}]]){const p=await b.newPage({viewport:vp});p.on('pageerror',e=>errs.push(e.message));
 await p.goto('file://'+path.resolve(process.argv[2])+'#s2');await p.waitForTimeout(500);
 for(let k=1;k<=4;k++){if(k>1){await p.keyboard.press('PageDown')}await p.waitForTimeout(k===4?7000:2500);await p.screenshot({path:`/tmp/s2_step${k}_${n}.png`});
  console.log(n,k,await p.evaluate(()=>{const c=document.querySelector('.ch.on');return c.scrollHeight>c.clientHeight+2}))}
 await p.close()}console.log('ERRORS:',errs.length?errs:'none');await b.close()})();
