import subprocess,numpy as np,cv2
W,H=720,1280
r=subprocess.run(['ffmpeg','-v','error','-i','hit_v1.mp4','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True,check=True).stdout
d=np.frombuffer(r,np.uint8).reshape(-1,H,W,3)
g=lambda i:cv2.cvtColor(d[i],cv2.COLOR_BGR2GRAY)
fm=np.zeros((H,W),np.uint8); fm[640:1240,60:640]=255
def face(src,dst):
    M=np.eye(2,3,dtype=np.float32)
    _,M=cv2.findTransformECC(g(dst),g(src),M,cv2.MOTION_AFFINE,(3,80,1e-5),fm,5)
    return cv2.warpAffine(d[src],M,(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
# eye band only, soft edges
m=np.zeros((H,W),np.float32); m[505:640,70:645]=1; m=cv2.GaussianBlur(m,(0,0),16)[...,None]
def eyes(dst,src=4): return (d[dst]*(1-m)+face(src,dst)*m)
out=[d[i].astype(np.float32) for i in range(0,5)]
e=[6,12,18,24,30,36,42,47]
for a,b in zip(e[:-1],e[1:]):
    out.append(np.mean([eyes(i) for i in range(a,b)],0))
def mid(x,n):
    i=int(x);f=x-i
    return d[i].astype(np.float32)*(1-f)+d[min(i+1,52)]*f
tail=[mid(49.6+k*.24,0) for k in range(11)]
for j,w in enumerate((.66,.33)):
    i=50; tail[j]=tail[j]*(1-w)+eyes(i)*w
out+=tail
np.save('hat.npy',np.clip(out,0,255).astype(np.uint8)); print(len(out))
