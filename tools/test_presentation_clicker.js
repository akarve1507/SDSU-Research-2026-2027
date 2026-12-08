// Simulates the presenter clicker (Page Down/Up, ".", F5). Usage: NODE_PATH=$(npm root -g) node tools/test_presentation_clicker.js presentations/2026-12-dimo-lab-talk/index.html
const path=require('path');const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto('file://'+path.resolve(process.argv[2]));await p.waitForTimeout(800);
 const state=()=>p.evaluate(()=>{const c=document.querySelector('.ch.on').id;let s='';
  if(c==='s2')s=[...document.querySelectorAll('.term')].find(b=>b.getAttribute('aria-pressed')==='true').dataset.k;
  if(c==='s3')s=document.getElementById('buildCap').textContent.slice(0,14);
  if(c==='s4')s=[...document.querySelectorAll('[data-m]')].find(b=>b.getAttribute('aria-pressed')==='true').dataset.m;
  return c+(s?':'+s:'')});
 const seq=[await state()];for(let i=0;i<14;i++){await p.keyboard.press('PageDown');await p.waitForTimeout(250);seq.push(await state())}
 console.log('PageDown x14:',seq.join(' > '));
 const back=[];for(let i=0;i<5;i++){await p.keyboard.press('PageUp');await p.waitForTimeout(250);back.push(await state())}
 console.log('PageUp x5:',back.join(' < '));
 await p.keyboard.press('.');console.log('blackout on:',await p.evaluate(()=>!document.getElementById('black').hidden));
 await p.keyboard.press('PageDown');console.log('blackout off after next, slide unchanged:',await p.evaluate(()=>document.getElementById('black').hidden),await state());
 await p.keyboard.press('F5');await p.waitForTimeout(300);console.log('F5 did not reload:',await state());
 console.log('ERRORS:',errs.length?errs:'none');await b.close()})();
