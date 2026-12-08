// Browser test of the DiMo Lab talk (5-slide temperature-only lab update deck): screenshots, errors, keys, controls.
// Usage from the repo root: NODE_PATH=$(npm root -g) node tools/test_presentation.js [path/to/index.html]
const path=require('path');const { chromium } = require('playwright');
const PAGE=process.argv[2]||path.join(__dirname,'..','presentations','2026-12-dimo-lab-talk','index.html');
(async()=>{const b=await chromium.launch();const errs=[];
 for(const [name,vp] of [['laptop',{width:1440,height:900}],['small',{width:1280,height:720}],['phone',{width:390,height:844}]]){
  const p=await b.newPage({viewport:vp});p.on('pageerror',e=>errs.push(name+': '+e.message));p.on('console',m=>{if(m.type()==='error')errs.push(name+' console: '+m.text())});
  await p.goto('file://'+path.resolve(PAGE));await p.waitForTimeout(1500);
  for(let i=1;i<=5;i++){
   await p.evaluate(k=>window.deckGo(k),i-1);
   await p.waitForTimeout(i===2?6000:1500);
   if(i===3){for(let k=0;k<4;k++){await p.keyboard.press('PageDown');await p.waitForTimeout(150)}await p.waitForTimeout(2500)}
   if(i===4){for(let k=0;k<4;k++){await p.keyboard.press('PageDown');await p.waitForTimeout(150)}await p.waitForTimeout(3000)}
   await p.mouse.move(vp.width/2,vp.height/2);await p.waitForTimeout(100);
   await p.screenshot({path:`/tmp/talk_shot_${name}_s${i}.png`});
   const r=await p.evaluate(()=>{const c=document.querySelector('.ch.on');return {id:c.id,count:document.getElementById('count').textContent,scroll:c.scrollHeight>c.clientHeight+2,wide:document.documentElement.scrollWidth>innerWidth}});
   console.log(name,JSON.stringify(r));
  }
  if(name==='laptop'){await p.keyboard.press('PageUp');await p.waitForTimeout(600);console.log('after PageUp from slide 5:',await p.textContent('#count'));
   await p.evaluate(()=>window.deckGo(1));await p.waitForTimeout(600);console.log('bar jump:',await p.textContent('#count'),await p.textContent('#covLive'));
   console.log('top bar gone:',await p.evaluate(()=>!document.querySelector('.bar')));
   await p.mouse.move(300,20);await p.evaluate(()=>window.deckGo(2));await p.waitForTimeout(600);await p.keyboard.press('PageDown');await p.waitForTimeout(300);console.log('build cap:',await p.textContent('#buildCap'));await p.evaluate(()=>window.deckGo(3));await p.waitForTimeout(600);await p.keyboard.press('PageDown');await p.keyboard.press('PageDown');await p.waitForTimeout(300);console.log('minn cap:',await p.textContent('#minnCap'));}
  await p.close()}
 console.log('ERRORS:',errs.length?errs:'none');await b.close()})();
