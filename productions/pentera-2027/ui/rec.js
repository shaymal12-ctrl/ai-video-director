const {chromium}=require('playwright');(async()=>{
const [,,html,out,secs]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+html);await p.waitForTimeout(500);
const n=Math.round(secs*25);for(let i=0;i<n;i++){await p.evaluate(t=>render(t),i/25);await p.screenshot({path:`${out}/f${String(i).padStart(4,'0')}.png`});}
await b.close();})();
