# Mustaqim Academy kanalidan hikmatli postlarni olib books/hikmat.json ga yozadi (GitHub Actions har 2 soatda yurgizadi)
import re, html, json, os, urllib.request
CH = "Mustaqim_Academy"; OUT = "books/hikmat.json"; IMG = "books/hikmat"; KEEP = 10
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read()
posts = {}
url = f"https://t.me/s/{CH}"
for _ in range(4):
    t = get(url).decode("utf8")
    blocks = re.findall(r'data-post="%s/(\d+)"(.*?)(?=data-post="|$)' % CH, t, re.S)
    for num, b in blocks:
        tx = re.search(r'tgme_widget_message_text[^>]*>(.*?)</div>', b, re.S)
        ph = re.search(r"tgme_widget_message_photo_wrap[^>]*background-image:url\('(https://[^']+)'\)", b)
        if not tx or not ph: continue
        s = re.sub(r"<br\s*/?>", "\n", tx.group(1)); s = html.unescape(re.sub(r"<[^>]+>", "", s)).strip()
        low = s.lower()
        if len(s) < 50 or "#" in s or "natija" in low or "vazifa" in low or "dars" in low or "sertifikat" in low or "guruh" in low or "imtihon" in low: continue
        dt = re.search(r'<time datetime="([^"]+)"', b)
        posts[int(num)] = {"id": int(num), "t": s, "src": ph.group(1), "d": dt.group(1)[:10] if dt else "", "u": f"https://t.me/{CH}/{num}"}
    if len(posts) >= KEEP or not blocks: break
    url = f"https://t.me/s/{CH}?before={min(int(n) for n, _ in blocks)}"
sel = sorted(posts.values(), key=lambda p: -p["id"])[:KEEP]
os.makedirs(IMG, exist_ok=True)
keep = set()
for p in sel:
    fn = f"{IMG}/{p['id']}.jpg"; keep.add(os.path.basename(fn))
    if not os.path.exists(fn):
        try: open(fn, "wb").write(get(p["src"]))
        except Exception: continue
    p["img"] = "hikmat/" + os.path.basename(fn); del p["src"]
sel = [p for p in sel if "img" in p]
for f in os.listdir(IMG):
    if f not in keep: os.remove(os.path.join(IMG, f))
old = open(OUT, encoding="utf8").read() if os.path.exists(OUT) else ""
new = json.dumps(sel, ensure_ascii=False, indent=1)
if new != old: open(OUT, "w", encoding="utf8").write(new)
print(len(sel), "ta hikmat. TAYYOR")
