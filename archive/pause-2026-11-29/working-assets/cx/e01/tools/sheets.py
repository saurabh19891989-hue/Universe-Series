import sys, json
sys.path.insert(0, sys.argv[1])
import e01
from PIL import Image, ImageDraw
d = e01.load_log()
acc = sorted(j for j, v in d["jobs"].items() if v["status"] == "accepted")
out = e01.REPO / "samples/e01/stills"; out.mkdir(parents=True, exist_ok=True)
W, H = 384, 216
for s in range(0, len(acc), 25):
    chunk = acc[s:s + 25]
    S = Image.new("RGB", (5 * W, ((len(chunk) + 4) // 5) * (H + 18)), "black"); D = ImageDraw.Draw(S)
    for k, j in enumerate(chunk):
        im = Image.open(e01.REPO / d["jobs"][j]["file"]).convert("RGB"); im.thumbnail((W, H))
        x, y = (k % 5) * W, (k // 5) * (H + 18); S.paste(im, (x, y)); D.text((x + 4, y + H + 3), j, fill="white")
    p = out / f"sheet-{s // 25 + 1:02d}.jpg"; S.save(p, quality=85); print(p.name, len(chunk), p.stat().st_size)
