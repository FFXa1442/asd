from pathlib import Path
from PIL import Image
from tqdm import tqdm

ROOT = Path("/dataset")   # 改成你的資料集根目錄

EXTS = {".png", ".jpg", ".jpeg"}

def fix_image(path: Path):
    try:
        im = Image.open(path)

        # 1️⃣ 強制 load 避免 truncated PNG
        im.load()

        # 2️⃣ 轉 RGB (去 alpha / 去 palette / 去 CMYK)
        if im.mode != "RGB":
            im = im.convert("RGB")

        # 3️⃣ 重新寫檔 (strip metadata)
        tmp = path.with_suffix(".tmp.jpg")
        im.save(tmp, "JPEG", quality=100, subsampling=0)

        # 4️⃣ 覆蓋原檔（改副檔名）
        new_path = path.with_suffix(".jpg")
        tmp.replace(new_path)

        # 如果原本是 png → 刪除
        if path != new_path:
            path.unlink()

        return True

    except Exception as e:
        print("FAIL:", path, e)
        return False


files = [p for p in ROOT.rglob("*") if p.suffix.lower() in EXTS]

ok = 0
for f in tqdm(files):
    if fix_image(f):
        ok += 1

print("fixed:", ok, "/", len(files))
