// uso: node render.js <pasta-saida> ; gera frames PNG a 15 fps (4,5 s) da cena.html
const {chromium}=require('playwright');const path=require('path');
(async()=>{const out=process.argv[2];const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file://'+path.resolve(__dirname,'cena.html'));
const fps=15,dur=4.5;for(let i=0;i<=fps*dur;i++){await p.evaluate(t=>window.render(t),i/fps);
await p.screenshot({path:`${out}/f${String(i).padStart(3,'0')}.png`});}
await b.close();})();
