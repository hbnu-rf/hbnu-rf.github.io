#!/usr/bin/env python3
"""갤러리·칩 목록용 작은 사진(gallery/t/*.webp, assets/chips/t/*.webp)을 만든다.

- 목록·미리보기 줄에는 작은 사진을, 크게 볼 때만 원본(gallery/*.jpg)을 쓴다.
- 새 사진이 생기거나 원본이 바뀐 것만 다시 만든다. sync.yml 이 매주 돌린다.
- 작은 사진이 없으면 화면은 원본을 대신 보여 주므로, 빠뜨려도 깨지지 않는다.
"""
import os
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIRS = [('gallery', 720), ('assets/chips', 640)]  # (폴더, 긴 변 픽셀)


def one(SRC, LONG):
    SRC = os.path.join(ROOT, SRC)
    DST = os.path.join(SRC, 't')
    os.makedirs(DST, exist_ok=True)
    keep, made = set(), 0
    for f in sorted(os.listdir(SRC)):
        stem, ext = os.path.splitext(f)
        if ext.lower() not in ('.jpg', '.jpeg', '.png'):
            continue
        src, dst = os.path.join(SRC, f), os.path.join(DST, stem + '.webp')
        keep.add(stem + '.webp')
        if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
            continue
        im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
        im.thumbnail((LONG, LONG), Image.LANCZOS)
        im.save(dst, 'WEBP', quality=72, method=6)
        made += 1
    for f in os.listdir(DST):  # 원본이 사라진 작은 사진 정리
        if f not in keep:
            os.remove(os.path.join(DST, f))
    print(f'{os.path.relpath(SRC, ROOT)}: 작은 사진 {made}장 새로 만듦, 전체 {len(keep)}장')


def main():
    for d, n in DIRS:
        one(d, n)


if __name__ == '__main__':
    main()
