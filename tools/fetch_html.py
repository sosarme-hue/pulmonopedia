"""Descarga imágenes libres de Wikimedia leyendo las páginas HTML (la API está limitada desde esta red)."""
import json, os, re, sys, time, io, html, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from imglist import IMGS
from PIL import Image
OUT = sys.argv[1]; META = os.path.join(OUT, "_meta.json"); os.makedirs(OUT, exist_ok=True)
ONLY = sys.argv[2:]  # claves concretas (opcional)
UA = "PulmonopediaBot/1.0 (https://pulmonopedia.com/; educational encyclopedia)"
meta = json.load(open(META)) if os.path.exists(META) else {}
OVR = json.load(open(os.path.join(os.path.dirname(__file__), "override.json"))) if os.path.exists(os.path.join(os.path.dirname(__file__), "override.json")) else {}
FREE = re.compile(r"(cc[ -]?by|cc0|public domain|dominio p|pd[- ]|^pd$|no restrictions|attribution|copyrighted free use|gfdl)", re.I)

def get(url, binary=False, tries=3):
    wait = 10
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            return data if binary else data.decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            print("  retry", i, e.code, url[:90], flush=True); time.sleep(wait); wait *= 2
        except Exception as e:
            print("  retry", i, e, flush=True); time.sleep(wait); wait *= 2
    return None

def tx(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<style.*?</style>", " ", s or "", flags=re.S)))).strip()

def fileinfo(fname):
    s = get("https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(fname.replace(" ", "_")))
    if not s: return None
    s = s.replace("&#95;", "_")
    def cls(c):
        m = re.search(r'class="[^"]*\b' + c + r'\b[^"]*"[^>]*>(.*?)</span>', s, re.S); return tx(m.group(1)) if m else ""
    lic, link = cls("licensetpl_short"), cls("licensetpl_link")
    m = re.search(r'id="fileinfotpl_aut"[^>]*>.*?</td>\s*<td[^>]*>(.*?)</td>', s, re.S)
    aut = tx(m.group(1)) if m else ""
    if not aut:
        m = re.search(r"author name string</a><span class='wbmi-snak-value-separator'>: </span><span class='wbmi-snak-value--value'>(.*?)</span>", s)
        aut = tx(m.group(1)) if m else ""
    if not aut: aut = cls("licensetpl_attr")
    aut = re.sub(r"\b(Own work|Trabajo propio)\b", "", aut).strip(" ;,.") or "Wikimedia Commons"
    m = re.search(r'<div class="fullImageLink"[^>]*>.*?href="([^"]+)"', s, re.S)
    orig = html.unescape(m.group(1)).split("?")[0] if m else None
    if orig and orig.startswith("//"): orig = "https:" + orig
    m = re.search(r'class="fileInfo">\(([\d,.]+) × ([\d,.]+) pixel', s) or re.search(r'([\d,.]+) × ([\d,.]+) pixels', s)
    w = int(re.sub(r"\D", "", m.group(1))) if m else 0
    m = re.search(r'id="fileinfotpl_desc"[^>]*>.*?</td>\s*<td[^>]*>(.*?)</td>', s, re.S)
    desc = tx(m.group(1))[:200] if m else ""
    if link.startswith("//"): link = "https:" + link
    return dict(license=lic, license_url=link, artist=aut[:160], orig=orig, w=w, desc=desc)

def thumb(orig, width=1280):
    # https://upload.wikimedia.org/wikipedia/commons/a/ab/Name.jpg -> .../thumb/a/ab/Name.jpg/1280px-Name.jpg
    m = re.match(r"(https://upload\.wikimedia\.org/wikipedia/commons/)(\w/\w\w/)([^/?]+)$", orig)
    if not m: return orig
    n = m.group(3); suf = ".png" if n.lower().endswith((".svg", ".tif", ".tiff")) else ""
    return f"{m.group(1)}thumb/{m.group(2)}{n}/{width}px-{n}{suf}"

def lead(title):
    s = get("https://en.wikipedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_")))
    if not s: return []
    # imágenes del artículo en orden (infobox primero); solo Commons
    out = []
    for m in re.finditer(r'(?:upload|thumb)\.wikimedia\.org/wikipedia/commons/(?:thumb/)?\w/\w\w/([^/"?]+)', s):
        f = urllib.parse.unquote(m.group(1))
        if f not in out and not re.search(r"(icon|logo|symbol|flag|Commons-|Wikidata|Question_book|Edit-clear|Ambox|padlock|Lock-|Folder|Speaker|Sound|\.ogg|\.webm)", f, re.I):
            out.append(f)
    return out[:6]

def search(q):
    s = get("https://commons.wikimedia.org/w/index.php?" + urllib.parse.urlencode({"search": q + " filetype:bitmap", "title": "Special:MediaSearch", "type": "image"}))
    s2 = get("https://commons.wikimedia.org/w/index.php?" + urllib.parse.urlencode({"search": q, "title": "Special:Search", "ns6": 1, "fulltext": 1})) or ""
    out = []
    for blob in (s2, s or ""):
        for m in re.finditer(r'href="/wiki/File:([^"#?]+)"', blob):
            f = urllib.parse.unquote(m.group(1)).replace("_", " ")
            if f not in out and re.search(r"\.(jpe?g|png|tiff?)$", f, re.I): out.append(f)
    return out[:8]

def main():
    global meta
    used = {v["file"].replace("_", " ") for v in meta.values()}
    keys = ONLY or [k for k in IMGS if k not in meta]
    for k in keys:
        t, q = IMGS.get(k, ("", k))
        cands = OVR.get(k, [])
        if not cands:
            cands = lead(t) if t else []
            time.sleep(1)
        tried = 0
        got = False
        for phase in (0, 1):
            for f in cands:
                f = f.replace("_", " ")
                if f in used: continue
                fi = fileinfo(f); time.sleep(1); tried += 1
                if not fi or not fi["orig"] or not FREE.search(fi["license"] or "") or (fi["w"] < int(os.environ.get("MINW","500")) and not f.lower().endswith(".svg")): continue
                url = thumb(fi["orig"], 960) if (fi["w"] > 960 or f.lower().endswith(".svg")) else thumb(fi["orig"], 500)
                raw = get(url, binary=True)
                if not raw and fi["w"] <= 960: raw = get(fi["orig"], binary=True, tries=1)
                if not raw: continue
                try:
                    im = Image.open(io.BytesIO(raw)); im.load()
                except Exception as e:
                    print("  bad image", f, e); continue
                if im.mode in ("RGBA", "LA", "P"):
                    im = im.convert("RGBA"); bg = Image.new("RGB", im.size, "white"); bg.paste(im, mask=im.split()[-1]); im = bg
                im = im.convert("RGB")
                if im.width > 1100: im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
                im.save(os.path.join(OUT, k + ".jpg"), "JPEG", quality=82, optimize=True, progressive=True)
                meta[k] = dict(file=f, artist=fi["artist"], license=fi["license"], license_url=fi["license_url"],
                               page="https://commons.wikimedia.org/wiki/File:" + urllib.parse.quote(f.replace(" ", "_")), w=im.width, h=im.height, desc=fi["desc"], via=("lead" if phase == 0 else "search"))
                used.add(f); json.dump(meta, open(META, "w"), ensure_ascii=False, indent=1)
                print("OK", k, "<-", f, "|", fi["license"], "|", fi["artist"][:40], flush=True); got = True; time.sleep(1); break
            if got or tried >= 8: break
            if os.environ.get("NOSEARCH"): break
            cands = search(q); time.sleep(1)
        if not got: print("NO IMAGE", k, flush=True)
    print("DONE", len(meta), flush=True)

if __name__ == "__main__":
    main()
