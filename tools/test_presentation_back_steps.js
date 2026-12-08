// Checks going BACK through build steps (slide 4 from step 5 to 2, slide 2 from step 4 to 3): the right figure must show. Usage: NODE_PATH=$(npm root -g) node tools/test_presentation_back_steps.js presentations/2026-12-dimo-lab-talk/index.html
const path=require('path');const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto('file://'+path.resolve(process.argv[2])+'#s4');await p.waitForTimeout(500);
 for(let k=0;k<4;k++){await p.keyboard.press('PageDown');await p.waitForTimeout(200)}await p.waitForTimeout(2500);
 for(let k=0;k<3;k++){await p.keyboard.press('PageUp');await p.waitForTimeout(300)}await p.waitForTimeout(600);
 await p.screenshot({path:'/tmp/s4_back_step2.png'});
 const r=await p.evaluate(()=>({chart:getComputedStyle(document.getElementById('cvPred')).visibility,diagram:getComputedStyle(document.getElementById('minnSvg')).visibility,step:document.querySelector('.m4 li.sel').dataset.s}));
 console.log(JSON.stringify(r));
 for(let k=0;k<3;k++){await p.keyboard.press('PageDown');await p.waitForTimeout(300)}await p.waitForTimeout(600);
 console.log(JSON.stringify(await p.evaluate(()=>({chart:getComputedStyle(document.getElementById('cvPred')).visibility,diagram:getComputedStyle(document.getElementById('minnSvg')).visibility,step:document.querySelector('.m4 li.sel').dataset.s}))));
 // also slide 2: go to step 4 and back to 3
 await p.evaluate(()=>window.deckGo(1));await p.waitForTimeout(300);for(let k=0;k<3;k++){await p.keyboard.press('PageDown');await p.waitForTimeout(200)}await p.waitForTimeout(800);await p.keyboard.press('PageUp');await p.waitForTimeout(400);
 console.log('slide2 back to step3:',JSON.stringify(await p.evaluate(()=>({band:getComputedStyle(document.getElementById('cvBand')).visibility,step:getComputedStyle(document.getElementById('cvStep')).visibility}))));
 console.log('ERRORS:',errs.length?errs:'none');await b.close()})();
