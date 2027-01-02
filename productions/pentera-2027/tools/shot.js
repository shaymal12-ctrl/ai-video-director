const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:1000}});
await p.goto('file://'+__dirname+'/ui.html');await p.waitForTimeout(300);
await p.screenshot({path:__dirname+'/ui0.png'});await p.evaluate(()=>document.body.className='press');await p.screenshot({path:__dirname+'/ui1.png'});
await p.evaluate(()=>{document.body.className='run';document.querySelector('.b').innerHTML='Testing…';document.querySelectorAll('.r span').forEach(e=>e.textContent='Testing')});
await p.screenshot({path:__dirname+'/ui2.png'});await b.close()})()
