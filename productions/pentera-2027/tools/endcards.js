// node endcards.js <out.png> : transparent 1920x1080 overlay, name card (left) + site address (right)
const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.setContent(`<style>*{margin:0}body{background:transparent;font-family:Inter}
.c{position:absolute;bottom:80px;height:138px;box-sizing:border-box;border-radius:10px;box-shadow:0 8px 18px rgba(0,0,0,.28)}
.l{left:96px;background:#fff;border-left:14px solid #FF6500;padding:17px 38px 0 28px}.n{font-size:54px;line-height:58px;font-weight:700;color:#141414;letter-spacing:-1px}.r{font-size:36px;line-height:44px;font-weight:500;color:#333}
.u{right:96px;background:#FF6500;color:#fff;font-size:50px;font-weight:700;padding:0 40px;line-height:138px;letter-spacing:-.5px}</style>
<div class="c l"><div class=n>Rita</div><div class=r>AppSec engineer</div></div><div class="c u">www.pentera.io</div>`);
await p.waitForTimeout(200);await p.screenshot({path:process.argv[2],omitBackground:true});await b.close()})()
