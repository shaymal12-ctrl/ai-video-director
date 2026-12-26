// node cards.js <outdir> : renders the "Fix this" cards as transparent PNGs
const{chromium}=require('playwright');(async()=>{const o=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:640,height:170}});
for(const n of['Login','Payment','Permissions']){await p.setContent(`<style>*{margin:0;box-sizing:border-box}body{background:transparent;font-family:Inter;padding:20px}
.c{display:inline-flex;align-items:center;gap:28px;background:#fff;border-radius:22px;padding:20px 22px 20px 34px;box-shadow:0 8px 18px rgba(0,0,0,.28)}
.n{font-size:50px;font-weight:700;color:#141414;letter-spacing:-1px}.f{background:#FF6500;color:#fff;font-size:42px;font-weight:700;border-radius:14px;padding:12px 26px;white-space:nowrap}</style><div class=c><div class=n>${n}</div><div class=f>Fix this</div></div>`);
await p.waitForTimeout(150);await p.screenshot({path:o+'/'+n+'.png',omitBackground:true,clip:await p.evaluate(()=>{const r=document.querySelector('.c').getBoundingClientRect();return{x:0,y:0,width:Math.ceil(r.right)+20,height:Math.ceil(r.bottom)+28}})})}await b.close()})()
