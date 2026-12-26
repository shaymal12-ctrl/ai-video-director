# ElevenLabs Music: three style options on the film's timing. python3 music3.py outdir [1 2 3]
import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
out=sys.argv[1]; pick=sys.argv[2:] or ["1","2","3"]
NEG=["vocals","singing","choir","spoken voice","shouts","cartoon comedy music","ukulele","whistling","lo-fi","fade out"]
S={
"1":("funk70",["original instrumental 1970s stunt-movie action funk","118 BPM","E minor","deep muted electric bass riff","tight dry vintage drum kit","wah-wah rhythm guitar","punchy brass section stabs","confident, cool, deadpan","warm analog tape sound","film score quality"],"brass stabs, wah guitar and full drums","muted electric bass and soft hi-hat only","one short tight brass and drum hit"),
"2":("spy",["original instrumental sly spy-caper score","112 BPM","D minor","pizzicato double bass","brushed drums and rimshots","twangy tremolo electric guitar","vibraphone","muted trumpet","sneaky, clever, elegant, deadpan","film score quality"],"full drums, tremolo guitar and bold muted brass","pizzicato bass and finger snaps only","one short vibraphone and brass hit"),
"3":("rock",["original instrumental big stadium rock for a sports-broadcast commercial","124 BPM","A minor","crunchy electric guitar riff","huge live drums","driving bass guitar","bold, heroic, confident","modern polished production"],"huge drums and layered power guitars, maximum energy","palm-muted bass guitar and soft kick only","one short power chord and drum hit"),
}
def run(k):
    n,g,full,low,hit=S[k]
    def sec(name,ms,pos,neg=()): return {"section_name":name,"positive_local_styles":pos,"negative_local_styles":list(neg),"duration_ms":ms,"lines":[]}
    plan={"positive_global_styles":g,"negative_global_styles":NEG,"sections":[
      sec("Opening",4400,["starts at once with "+hit,"then the groove kicks in","building energy"]),
      sec("Dialogue bed",3100,[low,"very sparse, quiet, lots of space"],["melody","brass","loud drums"]),
      sec("Stunts",3300,[full,"explosive entrance on the first beat","peak energy, accent hits"]),
      sec("Tension bed",6800,["sudden drop to quiet",low,"low suspense under a narrator"],["loud drums","busy melody"]),
      sec("The professionals",5600,["the main groove returns, light, cool and in control","medium energy, room for a narrator"],["wall of sound"]),
      sec("Button",3000,["abrupt full stop","silence",hit+" as a final button","hard ending"],["groove","long tail"])]}
    f=f"{out}/opt{k}_{n}.mp3"
    r=subprocess.run(["curl","-s","-o",f,"-w","%{http_code}","https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192","-H","xi-api-key: dummy","-H","Content-Type: application/json","-d",json.dumps({"composition_plan":plan,"model_id":"music_v1","respect_sections_durations":True})],capture_output=True,text=True)
    if r.stdout!="200": return k,r.stdout,open(f,errors="replace").read()[:400]
    d=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip()
    t=subprocess.run(["curl","-s","https://api.elevenlabs.io/v1/speech-to-text","-H","xi-api-key: dummy","-F","model_id=scribe_v1","-F","file=@"+f],capture_output=True,text=True).stdout
    return k,"ok",d,json.loads(t).get("text")
with ThreadPoolExecutor(3) as e:
    for r in e.map(run,pick): print(r)
