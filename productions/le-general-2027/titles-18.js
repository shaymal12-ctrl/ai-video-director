// args: out_dir total_end_start ; renders transparent 1080x1920 PNG titles for "18"
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const O=process.argv[2],K=path.resolve('exports/le_general_2027/kit/02 Logo and font');
const b=(f,m)=>`data:${m};base64,`+fs.readFileSync(path.join(K,f)).toString('base64');
const css=['Light','Regular','Medium'].map((n,i)=>`@font-face{font-family:P;font-weight:${[300,400,500][i]};src:url(${b('Font - Ping Hebrew/PingHebrew-'+n+'.otf','font/otf')})}`).join('')+
`*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;font-family:P;color:#fffaf0;direction:rtl;text-align:center;position:relative}
.c{position:absolute;left:90px;right:150px;top:1330px;font-weight:500;font-size:66px;line-height:1.25;text-shadow:0 2px 5px #000a,0 0 26px #0009}
.t{position:absolute;left:0;right:0;top:250px;text-shadow:0 2px 6px #0007,0 0 40px #0006}.t b{font-weight:500;font-size:132px;display:block;line-height:1.1}.t i{font-style:normal;font-weight:400;font-size:50px}
.e{position:absolute;inset:0;background:#0d1416}.e>*{position:absolute;left:0;right:0;margin:auto}`;
const caps=JSON.parse(fs.readFileSync(process.argv[3]));
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1920}});
const shot=async(h,n)=>{await p.setContent(`<style>${css}</style>`+h);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${O}/${n}.png`,omitBackground:true})};
for(let i=0;i<caps.length;i++)await shot((caps[i][0]>38?'<div style="position:absolute;left:0;right:0;top:1130px;height:560px;background:linear-gradient(#0a121500,#0a1215b8 38%,#0a1215b8 58%,#0a121500)"></div>':'')+`<div class=c>${caps[i][2]}</div>`,'c'+String(i).padStart(2,'0'));
await shot(`<div class=t><b>קומה 18</b><i><bdi dir=ltr>Le Général</bdi>, בת ים</i></div>`,'title');
await shot(`<div class=e><div style="top:560px;font-size:66px;font-weight:400">מעבר לים. מעל העיר.</div><img style="top:790px;width:720px" src="${b('Logo/Le-General-logo-full-gold.png','image/png')}"><div dir=ltr style="top:1085px;font-size:50px;letter-spacing:3px;color:#d9c592">legeneral.co.il</div><div style="top:1385px;font-size:35px">כל ההדמיות להמחשה בלבד. ההתקשרות כפופה לחוזה חתום.</div><div style="top:1440px;font-size:28px;color:#cfd3d0">הסרטון נוצר בעזרת בינה מלאכותית</div></div>`,'end');
await br.close()})();
