// node cover.js <dir with f.png w.png> <out.png>
const {chromium}=require('playwright');const [,,D,O]=process.argv;(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});
require('fs').writeFileSync(D+'/c.html',`<style>*{margin:0}body{width:1920px;height:1080px;overflow:hidden;position:relative;font-family:Inter}
.f{position:absolute;inset:0;background:url(f.png) center/cover}
.g{position:absolute;inset:0;background:linear-gradient(to top,rgba(8,10,22,.94) 0,rgba(8,10,22,.8) 20%,rgba(8,10,22,0) 46%)}
h1{position:absolute;left:96px;bottom:84px;color:#fff;font-weight:800;font-size:124px;letter-spacing:-4px;line-height:1}
img{position:absolute;right:96px;bottom:92px;width:400px}</style><div class=f></div><div class=g></div><h1>The stunt coordinator</h1><img src=w.png>`);
await p.goto('file://'+D+'/c.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:O});await b.close()})()
