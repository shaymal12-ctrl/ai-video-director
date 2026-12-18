from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
R='/home/user/ai-video-director/exports/le_general_2027'
FD=R+'/kit/02 Logo and font/Font - Ping Hebrew/PingHebrew-'
fT=ImageFont.truetype(FD+'Medium.otf',34); fB=ImageFont.truetype(FD+'Regular.otf',31); fS=ImageFont.truetype(FD+'Regular.otf',25)
base=Image.open(R+'/frames/noise/s03.png').convert('RGBA'); W,H=base.size
SX0,SY0,SX1,SY1=503,648,1028,1853
# clean the screen: blur the screen area so the old banner disappears
mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).rounded_rectangle((SX0,SY0,SX1,SY1),radius=70,fill=255)
reg=base.crop((SX0-80,SY0-80,SX1+80,SY1+80)).filter(ImageFilter.GaussianBlur(70))
blur=base.copy(); blur.paste(reg,(SX0-80,SY0-80))
dark=Image.new('RGBA',(W,H),(20,18,16,255)); blur=Image.blend(blur,dark,0.25)
clean=base.copy(); clean.paste(blur,(0,0),mask)
# notch back (keep top 60 px of screen from original: notch area)
dn=ImageDraw.Draw(clean); dn.rounded_rectangle((620,630,910,694),radius=28,fill=(14,14,15,255)); dn.rectangle((620,630,910,662),fill=(14,14,15,255))
NOTES=[((52,168,110),'צוות פרויקט (23)','מישהו ראה את הקובץ?'),
       ((60,120,220),'מנהל','יש לך רגע? רק שאלה קטנה'),
       ((235,140,40),'תזכורת','שיחה מחר 07:30')]
CX0,CX1,CH,GAP,TOP=522,1009,128,14,1010
def card(col,title,body,alpha):
    c=Image.new('RGBA',(CX1-CX0,CH),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle((0,0,CX1-CX0-1,CH-1),radius=30,fill=(238,236,232,int(225*alpha)))
    w=CX1-CX0
    d.rounded_rectangle((w-22-62,(CH-62)//2,w-22,(CH+62)//2),radius=15,fill=col+(int(255*alpha),))
    d.ellipse((w-22-46,(CH-30)//2,w-22-16,(CH+30)//2),fill=(255,255,255,int(255*alpha)))
    tx=w-22-62-18
    d.text((tx,30),title,font=fT,fill=(20,20,20,int(255*alpha)),anchor='ra',direction='rtl')
    d.text((tx,74),body,font=fB,fill=(45,45,45,int(255*alpha)),anchor='ra',direction='rtl')
    d.text((22,32),'עכשיו',font=fS,fill=(110,110,110,int(255*alpha)),anchor='la',direction='rtl')
    return c
N=72; times=[0.1,0.9,1.7]; tsilent=2.4; tdark=2.55
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
for i in range(N):
    t=i/24; im=clean.copy()
    shown=[k for k,tt in enumerate(times) if t>=tt]
    # newest on top
    for slot,k in enumerate(reversed(shown)):
        p=ease((t-times[k])/0.18)
        # target y: slot index; while entering, others slide from previous slot
        y=TOP+slot*(CH+GAP)
        if slot>0:
            newest=shown[-1]; q=ease((t-times[newest])/0.18)
            y=TOP+(slot-1)*(CH+GAP)+q*(CH+GAP)
        a=p if slot==0 else 1
        dy=-30*(1-p) if slot==0 else 0
        c=card(*NOTES[k],a)
        im.alpha_composite(c,(CX0,int(y+dy)))
    if t>=tsilent:
        a=ease((t-tsilent)/0.12)
        d=ImageDraw.Draw(im)
        d.rounded_rectangle((640,700,890,760),radius=30,fill=(30,30,30,int(230*a)))
        d.text((765,731),'מצב שקט',font=fS,fill=(255,90,80,int(255*a)),anchor='mm',direction='rtl')
    if t>=tdark:
        a=ease((t-tdark)/0.2)
        ov=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(ov).rounded_rectangle((SX0-6,SY0-6,SX1+6,SY1+6),radius=64,fill=(5,5,5,int(255*a)))
        im.alpha_composite(ov)
    z=1.62+0.06*i/N; cw=W/z; ch=cw*16/9; cx,cy=766,1240
    fr=im.crop((int(cx-cw/2),int(cy-ch/2),int(cx+cw/2),int(cy+ch/2))).resize((720,1280),Image.LANCZOS).convert('RGB')
    fr.save(f'/tmp/claude-0/s/511683449402/scratchpad/s03seq/{i:03d}.png')
