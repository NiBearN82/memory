"""把 site/covers 底下的封面縮成小圖（site/covers/_t/...），唱片牆用小圖，手機才不會因為記憶體不夠而當掉。
部署前在 GitHub Actions 裡執行；小圖不存進 repo（見 .gitignore）。"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent / "site" / "covers"
OUT = ROOT / "_t"
SIZE = 360

n = 0
for f in ROOT.rglob("*"):
    if not f.is_file() or OUT in f.parents or f.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp"):
        continue
    dst = OUT / f.relative_to(ROOT).with_suffix(".jpg")
    if dst.exists() and dst.stat().st_mtime >= f.stat().st_mtime:
        continue
    try:
        im = Image.open(f).convert("RGB")
        im.thumbnail((SIZE, SIZE), Image.LANCZOS)
        dst.parent.mkdir(parents=True, exist_ok=True)
        im.save(dst, quality=82, optimize=True)
        n += 1
    except Exception as e:
        print("縮圖失敗：", f, e)
print(f"縮圖：新增或更新 {n} 張")
