"""Build one offline HTML voting page from casting photos and short videos (.mp4).
python casting_page.py --title "Role" --out casting.html [--lang he|en] [--notes notes.json] img1.png img2.png ...
notes.json: {"img1.png": "one line about this candidate"}
"""
import argparse, base64, html, io, json, pathlib, sys

try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Pillow is missing. Run: pip install pillow")

T = {
    "en": dict(dir="ltr", yes="Yes", maybe="Maybe", no="No", note="What do you see here?", cmp="Compare", close="Close",
               pick="Pick one more to compare", copy="Copy my choices", copied="Copied. Paste it in a message.", manual="Copy the text below:",
               name="Your name", help="Vote for every one. Then copy your choices and send them.", left="{n} left to vote", done="All voted",
               none="no vote", cand="Candidate"),
    "he": dict(dir="rtl", yes="כן", maybe="אולי", no="לא", note="מה רואים כאן?", cmp="השוואה", close="סגירה",
               pick="בחרו עוד אפשרות להשוואה", copy="העתקת הבחירות שלי", copied="הועתק. מדביקים בהודעה.", manual="להעתיק את הטקסט שלמטה:",
               name="השם שלכם", help="מצביעים על כולם, מעתיקים את הבחירות ושולחים.", left="נשארו {n} להצבעה", done="הצבעתם על כולם",
               none="בלי הצבעה", cand="אפשרות"),
}


def media(path, alt):
    if pathlib.Path(path).suffix.lower() == ".mp4":
        raw = pathlib.Path(path).read_bytes()
        if len(raw) > 20e6:
            sys.exit(f"{path} is over 20 MB. Make a smaller copy first.")
        return f'<video controls loop playsinline preload="auto" onloadedmetadata="this.currentTime=0.1" aria-label="{alt}" src="data:video/mp4;base64,{base64.b64encode(raw).decode()}"></video>'
    return f'<img src="{data_uri(path)}" alt="{alt}">'


def data_uri(path, side=1100):
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    im.thumbnail((side, side), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=84)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    a = argparse.ArgumentParser()
    a.add_argument("images", nargs="+")
    a.add_argument("--title", required=True)
    a.add_argument("--out", default="casting.html")
    a.add_argument("--lang", choices=T, default="en")
    a.add_argument("--notes")
    o = a.parse_args()
    missing = [p for p in o.images if not pathlib.Path(p).is_file()]
    if missing:
        sys.exit("Not found: " + ", ".join(missing))
    notes = json.loads(pathlib.Path(o.notes).read_text("utf-8-sig")) if o.notes else {}
    unknown = set(notes) - {pathlib.Path(p).name for p in o.images}
    if unknown:
        sys.exit("notes.json has names that are not in the image list: " + ", ".join(sorted(unknown)))
    t = T[o.lang]
    e = html.escape
    cards = ""
    for n, p in enumerate(o.images, 1):
        line = notes.get(pathlib.Path(p).name, "")
        cards += (
            f'<article data-n="{n}">{media(p, e(t["cand"]) + " " + str(n))}<b class="num">{n}</b>'
            + (f'<p class="line">{e(line)}</p>' if line else "")
            + '<div class="v">' + "".join(f'<button data-v="{k}" aria-pressed="false">{e(t[k])}</button>' for k in ("yes", "maybe", "no"))
            + f'</div><input class="note" aria-label="{e(t["note"])}" placeholder="{e(t["note"])}">'
            + f'<button class="cmp" aria-pressed="false">{e(t["cmp"])}</button></article>'
        )
    js = json.dumps({**t, "title": o.title}, ensure_ascii=False).replace("<", "\\u003c")
    page = PAGE.replace("__LANG__", o.lang).replace("__DIR__", t["dir"]).replace("__HELP__", e(t["help"])).replace("__NAME__", e(t["name"]))
    page = page.replace("__COPY__", e(t["copy"])).replace("__CLOSE__", e(t["close"])).replace("__JS__", js)
    page = page.replace("__TITLE__", e(o.title)).replace("__CARDS__", cards)
    out = pathlib.Path(o.out)
    out.write_text(page, "utf-8")
    print(f"{out} | {len(o.images)} candidates | {out.stat().st_size / 1e6:.1f} MB")


PAGE = """<!doctype html><html lang="__LANG__" dir="__DIR__"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>__TITLE__</title><style>
*{box-sizing:border-box;margin:0}body{background:#17181a;color:#f3f1ec;font:17px/1.5 system-ui,"Segoe UI",Arial,sans-serif;padding-bottom:110px}
header{padding:28px 20px 18px;max-width:1240px;margin:auto}h1{font-size:clamp(26px,5vw,42px);line-height:1.15}header p{color:#b9b6ae;margin-top:6px}
main{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:22px;max-width:1240px;margin:auto;padding:0 20px}
article{position:relative;background:#222427;border-radius:10px;overflow:hidden}article img,article video{display:block;width:100%;aspect-ratio:3/4;object-fit:contain;background:#0e0f10}
.num{position:absolute;top:10px;inset-inline-start:10px;background:#f3f1ec;color:#17181a;min-width:44px;text-align:center;font-size:25px;line-height:44px;border-radius:6px}
.line{padding:12px 12px 0}.v{display:flex;gap:6px;padding:12px}button,input{font:inherit;color:inherit;min-height:44px;border-radius:6px;border:1px solid #55585e;background:none}
button{cursor:pointer;padding:0 14px}.v button{flex:1;padding:0 4px}button:focus-visible,input:focus-visible{outline:3px solid #ffd166;outline-offset:1px}
[data-v=yes][aria-pressed=true]{background:#5fd08a;color:#10251a;border-color:#5fd08a}[data-v=maybe][aria-pressed=true]{background:#ffd166;color:#2b2106;border-color:#ffd166}[data-v=no][aria-pressed=true]{background:#e5705f;color:#2a0d08;border-color:#e5705f}
article.no img,article.no video{opacity:.38}.note{width:calc(100% - 24px);margin:0 12px;padding:0 10px}.cmp{margin:10px 12px 12px;width:calc(100% - 24px)}.cmp[aria-pressed=true]{background:#f3f1ec;color:#17181a}
footer{position:fixed;inset:auto 0 0;background:#0e0f10;padding:12px 20px;display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:center}footer input{padding:0 10px;width:150px}#copy{background:#f3f1ec;color:#17181a;font-weight:700}#msg{color:#cfccc4}
dialog{margin:auto;border:0;padding:0;background:#0e0f10;color:inherit;width:min(96vw,1200px);max-height:96vh;border-radius:10px}#pair{display:grid;grid-template-columns:1fr 1fr;gap:4px}#pair div{position:relative}#pair img,#pair video{width:100%;max-height:82vh;object-fit:contain;display:block}dialog button{margin:10px}
textarea{width:100%;height:150px;font:inherit;background:#222427;color:inherit;border:1px solid #55585e}
</style><header><h1>__TITLE__</h1><p>__HELP__</p></header><main>__CARDS__</main>
<footer><input id="who" aria-label="__NAME__" placeholder="__NAME__"><button id="copy">__COPY__</button><span id="msg" role="status"></span></footer>
<dialog><div id="pair"></div><button id="close">__CLOSE__</button></dialog><script>
const T=__JS__,$=s=>document.querySelector(s),cards=[...document.querySelectorAll('article')],vote={},dlg=$('dialog');let pair=[];
const left=()=>{const n=cards.length-Object.keys(vote).length;$('#msg').textContent=n?T.left.replace('{n}',n):T.done};
const press=(b,on)=>b.setAttribute('aria-pressed',on);
const reset=()=>{pair=[];cards.forEach(c=>press(c.querySelector('.cmp'),false));left()};
cards.forEach(c=>{const n=c.dataset.n,vs=[...c.querySelectorAll('.v button')];
 vs.forEach(b=>b.onclick=()=>{if(vote[n]===b.dataset.v)delete vote[n];else vote[n]=b.dataset.v;vs.forEach(x=>press(x,vote[n]===x.dataset.v));c.classList.toggle('no',vote[n]==='no');left()});
 c.querySelector('.cmp').onclick=()=>{pair=pair.includes(c)?pair.filter(x=>x!==c):[...pair,c];cards.forEach(x=>press(x.querySelector('.cmp'),pair.includes(x)));
  if(pair.length===1)$('#msg').textContent=T.pick;else if(pair.length===2){$('#pair').replaceChildren(...pair.map(x=>{const d=document.createElement('div');d.append(x.querySelector('img,video').cloneNode(),x.querySelector('.num').cloneNode(true));return d}));dlg.showModal()}else left()}});
$('#close').onclick=()=>dlg.close();dlg.onclose=reset;
const text=()=>[T.title,$('#who').value.trim(),...cards.map(c=>{const n=c.dataset.n,k=c.querySelector('.note').value.trim();return n+': '+(vote[n]?T[vote[n]]:T.none)+(k?' - '+k:'')})].filter(Boolean).join('\\n');
$('#copy').onclick=async()=>{const s=text();try{await navigator.clipboard.writeText(s);$('#msg').textContent=T.copied}catch{const a=document.createElement('textarea');a.value=s;a.readOnly=true;$('#pair').replaceChildren(a);$('#msg').textContent=T.manual;dlg.showModal();a.select()}};
left();
</script></html>"""

if __name__ == "__main__":
    main()
