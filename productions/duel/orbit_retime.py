import subprocess,numpy as np,sys
S=sys.argv[1]
def fr(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,1280,720,3)
parts=[fr(f'{S}/o{i}.mp4') for i in range(3)]
N=72; TOT=3.97*96  # speed: faster at both ends, slower where they cross (46% of the source)
u=np.linspace(0,1,2000); sp=1.55-0.95*np.exp(-((u-.47)/.2)**2); pos=np.concatenate([[0],np.cumsum(sp)[:-1]]); pos=pos/pos[-1]*(TOT-1)
idx=np.interp(np.linspace(0,1,N),u,pos).round().astype(int)
out=[]
for k in idx:
    p=min(2,k//128); j=k-p*128; out.append(parts[p][min(j,len(parts[p])-1)])
np.save(f'{S}/orbit.npy',np.stack(out)); print(len(out),'cross at',np.argmin(abs(idx-44*4))/24)
