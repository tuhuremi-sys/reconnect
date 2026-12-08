"""gallery_src/ の画像から photos/01.jpg〜30.jpg と gallery.json を作り直す。

- 画像はファイル名順（先頭に 01_ などを付けると並び順を決められる）。最大30枚
- 長辺2048px以下に縮小し、JPEG（品質85）で保存。位置情報などのEXIFは消える
- 説明は gallery_src/info.json に書く（書かなければファイル名がタイトルになる）
"""
import json
import os
import sys
from datetime import date

from PIL import Image, ImageOps

SRC = "gallery_src"
OUT = "photos"
MAX_SLOTS = 30
MAX_SIDE = 2048
EXTS = (".jpg", ".jpeg", ".png", ".webp")


def main(root="."):
    src = os.path.join(root, SRC)
    out = os.path.join(root, OUT)
    os.makedirs(out, exist_ok=True)

    info = {}
    info_path = os.path.join(src, "info.json")
    if os.path.exists(info_path):
        with open(info_path, encoding="utf-8") as f:
            info = json.load(f)

    files = sorted(f for f in os.listdir(src) if f.lower().endswith(EXTS))
    if len(files) > MAX_SLOTS:
        print(f"::warning::画像が{len(files)}枚あります。先頭{MAX_SLOTS}枚だけ使います")
        files = files[:MAX_SLOTS]

    photos = []
    for i, name in enumerate(files, start=1):
        with Image.open(os.path.join(src, name)) as im:
            im = ImageOps.exif_transpose(im)  # スマホ写真の向きを直す
            im = im.convert("RGB")
            im.thumbnail((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
            im.save(os.path.join(out, f"{i:02d}.jpg"), "JPEG", quality=85, optimize=True)
        meta = info.get(name, {})
        photos.append({
            "title": meta.get("title", os.path.splitext(name)[0]),
            "author": meta.get("author", ""),
            "comment": meta.get("comment", ""),
            "tags": meta.get("tags", []),
            "date": meta.get("date", date.today().isoformat()),
        })

    # 使わなくなった枠の古い写真は消す
    for i in range(len(files) + 1, MAX_SLOTS + 1):
        p = os.path.join(out, f"{i:02d}.jpg")
        if os.path.exists(p):
            os.remove(p)

    with open(os.path.join(root, "gallery.json"), "w", encoding="utf-8") as f:
        json.dump({"photos": photos}, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"{len(photos)}枚でギャラリーを更新しました")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
