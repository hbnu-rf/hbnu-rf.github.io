#!/usr/bin/env python3
"""페이지별 공유 미리보기 사진(assets/og/*.jpg, 1200×630)을 만든다.

카카오톡·페이스북 등에 링크를 붙이면 페이지마다 다른 사진이 뜨게 한다.
사진을 바꾸고 싶으면 아래 PAGES 의 사진 경로만 고치고 다시 돌린다.
한글 글꼴(Noto Sans CJK)이 있는 컴퓨터에서 손으로 돌린다: python3 scripts/og_images.py
"""
import json
import os
import re
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'og')
FONT = '/usr/share/fonts/opentype/noto/NotoSansCJK-{}.ttc'
W, H, SPLIT = 1200, 630, 600
BAR = [(226, 96, 86), (220, 164, 108), (43, 145, 186), (48, 82, 106), (125, 152, 176)]


def font(w, size):
    return ImageFont.truetype(FONT.format(w), size, index=1)


def chips(n, skip=0):
    s = open(os.path.join(ROOT, 'chips.js'), encoding='utf-8').read()
    L = json.loads(s[s.index('['):s.rindex(']') + 1])
    good = [c['img'] for c in L if 0.75 < c['w'] / c['h'] < 1.35]
    return good[skip:skip + n]


def cover(im, w, h):
    return ImageOps.fit(im.convert('RGB'), (w, h), Image.LANCZOS, centering=(0.5, 0.42))


def right_panel(kind, src):
    w = W - SPLIT + 80
    if kind == 'photo':
        return cover(Image.open(os.path.join(ROOT, src)), w, H)
    if kind == 'portrait':
        p = Image.new('RGB', (w, H), (34, 42, 50))
        im = cover(Image.open(os.path.join(ROOT, src)), 380, 470)
        p.paste(im, ((w - 380) // 2 + 30, 80))
        return p
    # 칩 2×2
    p = Image.new('RGB', (w, H), (30, 37, 44))
    g, cw, ch = 14, (w - 80 - 14 * 3) // 2 + 20, (H - 14 * 3) // 2
    for i, f in enumerate(src):
        im = cover(Image.open(os.path.join(ROOT, f)), cw, ch)
        p.paste(im, (80 + g + (i % 2) * (cw + g) - 20, g + (i // 2) * (ch + g)))
    return p


def make(name, title, sub, kind, src, tag='국립한밭대학교 RF 집적회로 연구실'):
    base = Image.new('RGB', (W, H))
    # 배경: 왼쪽 위가 밝은 어두운 그라디언트
    bg = Image.new('RGB', (W, H), (36, 44, 52))
    glow = Image.new('L', (W, H), 0)
    ImageDraw.Draw(glow).ellipse((-300, -350, 700, 450), fill=90)
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    base = Image.composite(Image.new('RGB', (W, H), (72, 86, 98)), bg, glow)
    rp = right_panel(kind, src)
    mask = Image.new('L', rp.size, 255)
    d = ImageDraw.Draw(mask)
    for x in range(160):  # 왼쪽 끝을 배경으로 흐리게
        d.line((x, 0, x, H), fill=int(255 * (x / 160) ** 1.4))
    base.paste(rp, (SPLIT - 80, 0), mask)
    d = ImageDraw.Draw(base)
    for i, c in enumerate(BAR):
        d.rectangle((i * W // 5, 0, (i + 1) * W // 5, 9), fill=c)
    logo = Image.open(os.path.join(ROOT, 'assets', 'logo-light.png'))
    logo = logo.resize((int(logo.width * 0.44), int(logo.height * 0.44)), Image.LANCZOS)
    base.paste(logo, (66, 78), logo)
    d.text((72, 222), tag, font=font('Bold', 25), fill=(242, 205, 160))
    fs = 64 if len(title) <= 14 else 52
    d.text((70, 262), title, font=font('Bold', fs), fill=(244, 246, 248))
    y = 262 + fs + 34
    for line in sub.split('\n'):
        d.text((72, y), line, font=font('Regular', 27), fill=(200, 210, 218))
        y += 42
    d.text((72, 548), 'hbnu-rf.github.io', font=font('Regular', 22), fill=(150, 162, 172))
    base.save(os.path.join(OUT, name + '.jpg'), quality=86, optimize=True)


def main():
    os.makedirs(OUT, exist_ok=True)
    P = {'dhlee': ('이동호', 'Dong-Ho Lee'), 'ghjeong': ('정광현', 'Gwanghyeon Jeong'), 'jhlee': ('이재훈', 'Jaehun Lee')}
    pages = {
        # 이름: (한국어 제목, 한국어 설명, 영어 제목, 영어 설명, 종류, 사진)
        'research': ('Research', 'RF 전력증폭기 · 빔포밍 IC\nCryo-CMOS · RF 응용 시스템', 'Research', 'RF PAs · Beamforming ICs\nCryo-CMOS · RF Systems', 'chips', chips(4, 4)),
        'chips': ('Chip Gallery', '연구실이 설계·제작한\nGaAs · GaN · CMOS 칩', 'Chip Gallery', 'GaAs, GaN and CMOS chips\ndesigned in our lab', 'chips', chips(4)),
        'people': ('People', '지도교수 · 대학원생 · 학부연구생', 'People', 'Faculty, students and alumni', 'photo', 'gallery/g034.jpg'),
        'publications': ('Publications', '저널 · 국제학회 논문, 특허, 수상', 'Publications', 'Papers, patents and awards', 'photo', 'gallery/g069.jpg'),
        'news': ('News', '연구실 소식 · 세미나 · 학회 · 갤러리', 'News', 'News, seminars and gallery', 'photo', 'gallery/g013.jpg'),
        'contact': ('Join Us', '대학원생 · 학부연구생 모집', 'Join Us', 'Graduate students and\nundergraduate researchers wanted', 'photo', 'gallery/g053.jpg'),
    }
    for k, (ko, en) in P.items():
        pages[k] = (f'{ko} 교수', f'{en}\n국립한밭대학교', f'Prof. {en}', 'Hanbat National University', 'portrait', f'photos/{k}.jpg')
    for name, (tk, sk, te, se, kind, src) in pages.items():
        make(name, tk, sk, kind, src)
        make(name + '-en', te, se, kind, src, tag='RF Integrated Circuits & Systems Lab')
    print('만듦:', len(pages) * 2)


if __name__ == '__main__':
    main()
