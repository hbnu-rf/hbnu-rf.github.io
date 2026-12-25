#!/usr/bin/env python3
"""메뉴별 주소(/research/, /en/chips/ …)용 페이지를 index.html 에서 만든다.

- index.html 하나가 원본이다. 이 스크립트는 그 사본을 메뉴별 폴더에 두고,
  페이지마다 제목·설명·대표 주소(canonical)·언어를 바꿔 검색엔진이 따로 읽게 한다.
- sitemap.xml, robots.txt, rss.xml(소식 목록, 네이버 수집용)도 함께 만든다.
- GitHub Actions(pages.yml, sync.yml)가 index.html 이 바뀔 때마다 자동으로 돌린다.
  손으로 만든 폴더(research/ 등)는 고치지 말고 index.html 을 고친다.
"""
import hashlib
import html
import json
import os
import re
import shutil
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://hbnu-rf.github.io'
GEN_MARK = '<!-- 자동 생성 파일 (scripts/build_pages.py): 직접 고치지 말고 index.html 을 고치세요 -->'

PROFS = {
    'dhlee': ('이동호', 'Dong-Ho Lee'),
    'ghjeong': ('정광현', 'Gwanghyeon Jeong'),
    'jhlee': ('이재훈', 'Jaehun Lee'),
}

# 화면: (한국어 제목, 한국어 설명, 영어 제목, 영어 설명)
VIEWS = {
    '': ('HBNU-RF Group · 국립한밭대학교 RF 집적회로 연구실',
         '국립한밭대학교 HBNU-RF Group. 5G·6G·IoT·위성통신용 RF 송수신기와 GaN·GaAs MMIC, 빔포밍 IC, 양자컴퓨터용 Cryo-CMOS 회로를 연구합니다.',
         'HBNU-RF Group · RF Integrated Circuits & Systems Lab, Hanbat National University',
         'HBNU-RF Group at Hanbat National University (Daejeon, Korea) designs RF transceivers, GaN/GaAs MMICs, beamforming ICs and cryo-CMOS circuits for 5G/6G, IoT and satellite communications.'),
    'research': ('연구 분야 · HBNU-RF Group',
                 'RF 전력증폭기·프런트엔드 MMIC, 밀리미터파 빔포밍 IC, 양자컴퓨터용 Cryo-CMOS, RF·초음파 응용 시스템 연구.',
                 'Research · HBNU-RF Group',
                 'RF power amplifiers and front-end MMICs, mmWave beamforming ICs, cryo-CMOS for quantum computers, and RF/ultrasonic application systems.'),
    'chips': ('칩 갤러리 · HBNU-RF Group',
              '연구실이 설계·제작해 논문으로 발표한 GaAs·GaN·CMOS 칩과 모듈 사진, 공정, 주파수, 성능.',
              'Chip Gallery · HBNU-RF Group',
              'Die photos and key specs of GaAs, GaN and CMOS chips and modules designed and published by HBNU-RF Group: PAs, LNAs, limiters, phase shifters and transceivers.'),
    'people': ('구성원 · HBNU-RF Group', '지도교수와 대학원생·학부연구생, 졸업생.',
               'People · HBNU-RF Group', 'Faculty, graduate students, undergraduate researchers and alumni of HBNU-RF Group.'),
    'publications': ('연구 성과 · HBNU-RF Group', '저널·국제학회 논문, 특허, 수상, 초청강연.',
                     'Publications · HBNU-RF Group', 'Journal and conference papers, patents, awards and invited talks of HBNU-RF Group.'),
    'projects': ('연구 과제 · HBNU-RF Group', '수행 중이거나 완료한 정부·산학 연구과제.',
                 'Projects · HBNU-RF Group', 'Government and industry research projects of HBNU-RF Group.'),
    'news': ('소식 · HBNU-RF Group', '연구실 소식, 세미나, 주요 학회 일정, 갤러리.',
             'News · HBNU-RF Group', 'News, seminars, upcoming conferences and gallery of HBNU-RF Group.'),
    'contact': ('대학원·학부연구생 모집 · HBNU-RF Group', '대학원생과 학부연구생을 모집합니다. 연락처와 찾아오는 길.',
                'Join Us · HBNU-RF Group', 'We are recruiting graduate students and undergraduate researchers. Contact and directions.'),
}
# 연구 분야 상세 (메뉴에는 없고 Research 화면에서 한 번 더 눌러 들어감)
TOPIC_PAGES = {
    'research/frontend': ('RF 전력증폭기 · 프런트엔드 MMIC · HBNU-RF Group', 'GaAs pHEMT·GaN 공정의 전력증폭기(PA), 저잡음증폭기(LNA), 스위치, 리미터 MMIC 연구와 칩, 논문, 과제.',
                          'RF Power Amplifiers & Front-End MMICs · HBNU-RF Group', 'GaAs pHEMT and GaN power amplifiers, low-noise amplifiers, switches and limiter MMICs: chips, papers and projects of HBNU-RF Group.'),
    'research/beamforming': ('밀리미터파 · 빔포밍 IC · HBNU-RF Group', '5G NR 28/37 GHz 이중대역 프런트엔드, 위상변위기, 빔포밍 모듈, 위성 NB-IoT 빔포밍 프런트엔드 연구.',
                             'mmWave & Beamforming ICs · HBNU-RF Group', '5G NR 28/37 GHz dual-band front-ends, phase shifters, beamforming modules and satellite NB-IoT beamforming front-ends.'),
    'research/cryo-cmos': ('Cryo-CMOS · 양자컴퓨터용 극저온 집적회로 · HBNU-RF Group', '큐비트 제어·판독용 극저온 CMOS 회로와 CMOS RF 송수신기, IoT용 CMOS 전력증폭기 연구.',
                           'Cryo-CMOS for Quantum Computers · HBNU-RF Group', 'Cryogenic CMOS circuits for qubit control and readout, CMOS RF transceivers and CMOS power amplifiers for IoT.'),
    'research/systems': ('RF · 초음파 응용 시스템 · HBNU-RF Group', '초음파 구동회로, 레이더, 금속탐지기, RF 신호 기반 고장 진단 등 RF 응용 시스템 연구와 산학 과제.',
                         'RF & Ultrasonic Systems · HBNU-RF Group', 'Ultrasonic drivers, radar, metal detectors and RF-signal-based fault diagnosis: application systems and industry projects.'),
}
VIEWS.update(TOPIC_PAGES)
for k, (ko, en) in PROFS.items():
    VIEWS[k] = (f'{ko} 교수 · HBNU-RF Group', f'국립한밭대학교 {ko} 교수 ({en}): 경력, 연구 관심 분야, 논문, 과제.',
                f'Prof. {en} · HBNU-RF Group', f'Prof. {en}, Hanbat National University: biography, research interests, publications and projects.')

# 영어로 옮긴 화면 (sitemap 에 영어 주소를 넣는 범위)
EN_VIEWS = {'', 'research', 'chips', 'people', 'contact', *PROFS, *TOPIC_PAGES}


# 공유 미리보기 사진 (scripts/og_images.py 가 만듦). 없는 페이지는 assets/og.jpg
OG_V = '1'


def og_image(lang, path):
    name = 'research' if path.startswith('research/') else path
    f = os.path.join(ROOT, 'assets', 'og', name + ('-en' if lang == 'en' else '') + '.jpg')
    if name and os.path.exists(f):
        return f"{SITE}/assets/og/{os.path.basename(f)}?v={OG_V}"
    return f'{SITE}/assets/og.jpg?v=2'


def url(lang, path):
    return f"{SITE}{'/en' if lang == 'en' else ''}/{path + '/' if path else ''}"


def page(tpl, lang, path, noindex=False):
    t_ko, d_ko, t_en, d_en = VIEWS.get(path, VIEWS[''])
    title, desc = (t_en, d_en) if lang == 'en' else (t_ko, d_ko)
    u = url(lang, path)
    s = tpl
    s = re.sub(r'<html lang="[^"]*"', f'<html lang="{lang}"', s, count=1)
    s = re.sub(r'<title>.*?</title>', f'<title>{html.escape(title)}</title>', s, count=1, flags=re.S)
    s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc), s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + html.escape(title), s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + html.escape(desc), s, count=1)
    s = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + u, s, count=1)
    s = re.sub(r'(<meta property="og:locale" content=")[^"]*', lambda m: m.group(1) + ('en_US' if lang == 'en' else 'ko_KR'), s, count=1)
    img = og_image(lang, path)
    s = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + img, s, count=1)
    s = re.sub(r'(<meta name="twitter:image" content=")[^"]*', lambda m: m.group(1) + img, s, count=1)
    s = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + u, s, count=1)
    alt = (f'<link rel="alternate" hreflang="ko" href="{url("ko", path)}">'
           + (f'<link rel="alternate" hreflang="en" href="{url("en", path)}">' if path in EN_VIEWS else '')
           + f'<link rel="alternate" hreflang="x-default" href="{url("ko", path)}">')
    s = re.sub(r'<!--hreflang-->.*?<!--/hreflang-->', f'<!--hreflang-->{alt}<!--/hreflang-->', s, count=1, flags=re.S)
    if noindex:
        s = s.replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"', 1)
    return s


def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    old = open(p, encoding='utf-8').read() if os.path.exists(p) else None
    if old != text:
        open(p, 'w', encoding='utf-8').write(text)


def rss():
    """data.js 의 소식(news)으로 rss.xml 을 만든다. 구글 사이트 동기화 뒤 매일 갱신된다."""
    import json
    from email.utils import format_datetime
    from datetime import datetime, timezone, timedelta
    from xml.sax.saxutils import escape
    s = open(os.path.join(ROOT, 'data.js'), encoding='utf-8').read()
    news = json.loads(s[s.index('{'):s.rindex('}') + 1]).get('news', [])
    kst = timezone(timedelta(hours=9))
    items = []
    for i, n in enumerate(news[:30]):
        m = re.match(r'(\d{4})\D+(\d{1,2})(?:\D+(\d{1,2}))?', str(n[0]))
        d = datetime(int(m.group(1)), int(m.group(2)), int(m.group(3) or 1), 9, tzinfo=kst) if m else datetime.now(kst)
        t = re.sub(r'\s+', ' ', str(n[1])).strip()
        items.append(f'<item><title>{escape(t[:120])}</title><link>{SITE}/news/</link>'
                     f'<guid isPermaLink="false">hbnu-rf-news-{escape(str(n[0]))}-{hashlib.md5(t.encode()).hexdigest()[:10]}</guid>'
                     f'<pubDate>{format_datetime(d)}</pubDate><description>{escape(t)}</description></item>')
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel>'
            f'<title>HBNU-RF Group 소식</title><link>{SITE}/</link>'
            '<description>국립한밭대학교 RF 집적회로 연구실(HBNU-RF Group) 소식</description><language>ko</language>'
            + ''.join(items) + '</channel></rss>\n')


def main():
    src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    assert '<!--hreflang-->' in src, 'index.html 에 <!--hreflang--><!--/hreflang--> 표시가 필요합니다'
    # 원본(루트)에도 hreflang 를 채워 둔다
    root = page(src, 'ko', '')
    write('index.html', root)
    tpl = root
    marked = tpl.replace('<head>', '<head>\n' + GEN_MARK, 1)

    made = set()
    for lang in ('ko', 'en'):
        for path in VIEWS:
            if lang == 'ko' and path == '':
                continue
            rel = ('en/' if lang == 'en' else '') + (path + '/' if path else '') + 'index.html'
            write(rel, page(marked, lang, path))
            made.add(rel)
        for k in PROFS:  # 교수 실적 보고서 화면: 주소만 열리게, 검색에는 빼기
            rel = ('en/' if lang == 'en' else '') + f'{k}/report/index.html'
            write(rel, page(marked, lang, k, noindex=True))
            made.add(rel)
    write('404.html', page(marked, 'ko', '', noindex=True))

    # 예전에 만들었다가 지금은 없는 화면 폴더 정리
    for top in [d for d in os.listdir(ROOT) if os.path.isdir(os.path.join(ROOT, d))] + ['en/' + d for d in (os.listdir(os.path.join(ROOT, 'en')) if os.path.isdir(os.path.join(ROOT, 'en')) else [])]:
        f = os.path.join(ROOT, top, 'index.html')
        if os.path.exists(f) and GEN_MARK in open(f, encoding='utf-8').read() and (top.rstrip('/') + '/index.html') not in made:
            shutil.rmtree(os.path.join(ROOT, top))

    today = (datetime.now(timezone.utc) + timedelta(hours=9)).strftime('%Y-%m-%d')
    rows = []
    for path in VIEWS:
        for lang in (('ko', 'en') if path in EN_VIEWS else ('ko',)):
            alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{url(l, path)}"/>'
                           for l in (('ko', 'en') if path in EN_VIEWS else ('ko',)))
            pr = '1.0' if path == '' else ('0.8' if path in ('research', 'chips', 'people', 'contact') or path.startswith('research/') else '0.6')
            rows.append(f'<url><loc>{url(lang, path)}</loc><lastmod>{today}</lastmod><priority>{pr}</priority>{alts}</url>')
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(rows) + '\n</urlset>\n')
    # 날짜만 바뀐 경우에는 다시 쓰지 않음 (불필요한 커밋 방지)
    p = os.path.join(ROOT, 'sitemap.xml')
    if not os.path.exists(p) or re.sub(r'<lastmod>[^<]*</lastmod>', '', open(p, encoding='utf-8').read()) != re.sub(r'<lastmod>[^<]*</lastmod>', '', sm):
        write('sitemap.xml', sm)
    write('rss.xml', rss())
    write('robots.txt', 'User-agent: *\nDisallow: /members.html\nDisallow: /leave.html\n\nSitemap: https://hbnu-rf.github.io/sitemap.xml\n')
    print(f'pages: {len(made)} + 404, sitemap: {len(rows)} urls')


if __name__ == '__main__':
    main()
