// "קומה 18" title in the Le Général language. args: out_dir ; writes 52 transparent frames (24 fps)
// The official lines mark builds floor by floor from the ground. Its two offset lines are floors 17-18: when they land, the number appears beside them.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const O=process.argv[2],K=path.resolve('exports/le_general_2027/kit/02 Logo and font');
const b=(f,m)=>`data:${m};base64,`+fs.readFileSync(path.join(K,f)).toString('base64');
const font=n=>b('Font - Ping Hebrew/PingHebrew-'+n+'.otf','font/otf');
// official white logo file: its first part is the lines mark (green ground, white mark: brand colours)
const mark=fs.readFileSync(K+'/Logo/Le-General-logo-full-white.svg','utf8').match(/<svg[^>]*viewBox="0 0 1410[\s\S]*?<\/svg>/)[0].replace(/ x="[^"]*" y="[^"]*"/,'');
const html=`<style>@font-face{font-family:P;font-weight:200;src:url(${font('Extralight')})}@font-face{font-family:P;font-weight:300;src:url(${font('Light')})}
*{margin:0}body{width:1080px;height:1920px;position:relative;font-family:P;overflow:hidden}
#sh{position:absolute;inset:0 0 auto 0;height:900px;background:radial-gradient(ellipse 660px 470px at 330px 400px,#1c4750ea 0,#1c4750cc 48%,#1c475000 100%),linear-gradient(#1c4750e6 0,#1c4750a6 36%,#1c475000 70%)}
#m{position:absolute;left:104px;top:222px;height:420px}#m svg{height:420px;width:auto;display:block;overflow:visible}
.g{color:#fff}
.w{position:absolute;overflow:hidden}
#k{left:334px;top:200px;width:330px;height:104px}#k div{font-weight:300;font-size:88px;line-height:104px;direction:rtl;text-align:right;letter-spacing:9px;width:312px}
#n{left:306px;top:298px;width:346px;height:262px}#n div{font-weight:200;font-size:340px;line-height:264px;text-align:right;letter-spacing:0;white-space:nowrap}
#l{position:absolute;left:334px;top:574px;height:3px;background:#fff}
#b{position:absolute;left:334px;top:592px}#b img{width:312px}</style>
<div id=sh></div><div id=m>${mark}</div><div class=w id=k><div class=g>קומה</div></div><div class=w id=n><div class=g>18</div></div><div id=l></div><div id=b><img src="${b('Logo/Le-General-wordmark-white.png','image/png')}"></div>`;
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});await p.setContent(html);await p.evaluate(()=>document.fonts.ready);
console.log(await p.evaluate(()=>{const r=[...document.querySelectorAll('#m rect')];return r.length+' '+JSON.stringify(r[15].getBoundingClientRect())+JSON.stringify(document.querySelector('#m svg').getBoundingClientRect())}));
const only=process.argv[3]?[+process.argv[3]]:[...Array(52).keys()];
for(const i of only){await p.evaluate(t=>{const c=(a,d)=>{const x=Math.min(1,Math.max(0,(t-a)/d));return 1-Math.pow(1-x,3)};
const out=1-Math.min(1,Math.max(0,(t-1.62)/.27)),q=s=>document.querySelector(s);document.body.style.opacity=out;q('#sh').style.opacity=c(0,.4);
const r=[...document.querySelectorAll('#m rect')],N=r.length;r.forEach((e,j)=>{const f=N-1-j,x=c(.04+f*.026,.2);e.style.opacity=x;e.style.transform=`translateX(${(1-x)*-500}px)`});
q('#k div').style.transform=`translateY(${(1-c(.34,.4))*104}px)`;q('#n div').style.transform=`translateY(${(1-c(.4,.5))*268}px)`;q('#l').style.width=312*c(.36,.5)+'px';q('#b').style.opacity=c(.65,.4)},i/24);
await p.screenshot({path:`${O}/${String(i).padStart(3,'0')}.png`,omitBackground:true})}
await br.close()})();
