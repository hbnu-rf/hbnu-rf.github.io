#!/usr/bin/env python3
"""기존 구글 사이트(sites.google.com/view/hbnu-rf)의 공개 페이지를 읽어 data.js 를 새로 만든다.

- 논문/학회/특허/수상·강연·저서, 과제, 소식, 세미나 일정, 구성원, 졸업생, 갤러리 행사를 가져온다.
- 사람이 손으로 정한 값(연구 분야 수정, 갤러리 원본 사진, 외부 링크 등)은 data/overrides.json 이 우선한다.
- 갤러리 사진은 이미 저장소에 있는 파일(data/gallery_local.json)을 그대로 쓰고,
  새 행사만 공개 사진을 내려받아 gallery/ 에 추가한다(로그인해야 보이는 사진은 건너뜀).
실행: python scripts/sync.py   (표준 라이브러리 + Pillow)
"""
import datetime as dt
import html
import io
import json
import os
import re
import sys
import urllib.request
from html.parser import HTMLParser

BASE = 'https://sites.google.com/view/hbnu-rf'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
UA = {'User-Agent': 'Mozilla/5.0 (hbnu-rf site sync; +https://github.com/hbnu-rf/hbnu-rf.github.io)'}
KST = dt.timezone(dt.timedelta(hours=9))
TODAY = dt.datetime.now(KST).date()


def get(url, binary=False):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        b = r.read()
    return b if binary else b.decode('utf-8', 'replace')


# ---------------------------------------------------------------- HTML -> blocks
class Blocks(HTMLParser):
    """문단 단위 텍스트(+링크)와 이미지(캐러셀 포함)를 문서 순서대로 모은다."""
    BLOCK = {'p', 'li', 'h1', 'h2', 'h3', 'h4', 'div', 'br', 'td'}

    def __init__(self):
        super().__init__()
        self.out, self.buf, self.links, self.skip = [], '', [], 0

    def flush(self):
        t = re.sub(r'\s+', ' ', self.buf).strip()
        if t:
            self.out.append(('T', t, self.links))
        self.buf, self.links = '', []

    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag in ('script', 'style'):
            self.skip += 1
        if tag in self.BLOCK:
            self.flush()
        if a.get('aria-label') == 'Image carousel':
            self.flush(); self.out.append(('C', '', []))
        m = re.search(r'url\((https://sites\.google\.com/[^)]*sitesv-images[^)]+)\)', a.get('style') or '')
        if m:
            self.flush(); self.out.append(('I', html.unescape(m.group(1)), []))
        if tag == 'img' and 'sitesv-images' in (a.get('src') or ''):
            self.flush(); self.out.append(('I', a['src'], []))
        if tag == 'a' and a.get('href'):
            h = a['href']
            m = re.match(r'https://www\.google\.com/url\?q=([^&]+)', h)
            if m:
                h = urllib.request.unquote(m.group(1))
            self.links.append(h)

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.skip -= 1
        if tag in self.BLOCK:
            self.flush()

    def handle_data(self, d):
        if not self.skip:
            self.buf += d


def blocks(path):
    p = Blocks()
    p.feed(get(BASE + path))
    p.flush()
    out = []
    for k, t, links in p.out:
        t = re.sub(r'(Google Sites|Report abuse|Page details|Page updated).*$', '', t).strip()
        if k != 'T' or t:
            ext = [h for h in links if h.startswith('http') and 'sites.google.com/view' not in h]
            out.append((k, t, ext))
    return out


def body(path, start):
    """메뉴 다음, 페이지 제목(start)이 마지막으로 나온 곳부터의 텍스트 블록."""
    b = blocks(path)
    idx = max(i for i, x in enumerate(b) if x[0] == 'T' and x[1] == start)
    return b[idx + 1:]


# ---------------------------------------------------------------- publications
def split_cite(t):
    m = re.match(r'^(.*?)[,]?\s*[“"](.+?)[,]?\s*[”"]\s*,?\s*(.*)$', t)
    if not m:
        return None
    au, ti, ve = m.groups()
    doi = ''
    md = re.search(r'\((10\.[^)\s]+)\)?', ve)
    if md:
        doi = md.group(1)
    ve = re.sub(r'\s*\((10\.[^)]*|Link)\)?', '', ve).strip().rstrip('.').strip()
    return au.strip().rstrip(','), ti.strip().rstrip(',').strip(), ve, doi


def year_of(s, fallback=0):
    ys = re.findall(r'(?<!\d)((?:19|20)\d\d)(?!\d)', s)
    return int(ys[-1]) if ys else fallback


def section(items, kind, region):
    out, hdr = [], 0
    for k, t, links in items:
        if k != 'T':
            continue
        if re.fullmatch(r'~?(20\d\d)', t):
            hdr = int(t.strip('~')); continue
        c = split_cite(t)
        if not c:
            continue
        au, ti, ve, doi = c
        prep = '(Prepared)' in t
        url = links[0] if links else ('https://doi.org/' + doi if doi else '')
        out.append({'k': kind, 'r': region, 'y': 0 if prep else year_of(ve, hdr), 'a': au, 't': ti,
                    'v': '' if prep else ve, 'u': url})
    return out


def cut(items, a, b=None):
    i = next((n for n, x in enumerate(items) if x[1] == a), -1)
    j = next((n for n, x in enumerate(items) if b and x[1] == b and n > i), len(items))
    return items[i + 1:j]


def publications():
    P = []
    j = body('/publications/journals', 'Journals')
    P += section(cut(j, 'International Journals', 'Domestic Journals'), 'j', 'i')
    P += section(cut(j, 'Domestic Journals'), 'j', 'd')
    c = body('/publications/conferences', 'Conferences')
    P += section(cut(c, 'International Conferences', 'Domestic Conferences'), 'c', 'i')
    if any(x[1] == 'Domestic Conferences' for x in c):
        P += section(cut(c, 'Domestic Conferences'), 'c', 'd')
    pt = body('/publications/patents', 'Patents')
    for region, a, b in (('i', 'International Patents', 'Domestic Patents'), ('d', 'Domestic Patents', None)):
        for k, t, _ in cut(pt, a, b):
            m = re.match(r'^(.*?)[,]?\s*[“"](.+?)[”"]\s*,\s*(.*)$', t)
            if not m:
                continue
            au, ti, rest = m.groups()
            st = 'PCT 출원' if 'PCT' in rest else ('등록' if 'registration' in rest else ('출원' if 'application' in rest else ''))
            num = re.sub(r'Patent (registration|application) number\s*', '', rest).strip().rstrip('.')
            P.append({'k': 'p', 'r': region, 'y': year_of(rest), 'a': au.strip().rstrip(','), 't': ti.strip(),
                      'v': (st + ' · ' if st else '') + num, 'u': ''})
    aw = body('/publications/awards', 'Awards')
    for k, t, _ in cut(aw, 'Awards', 'Invited Talk'):
        m = re.match(r'^(.*?)[,]?\s*[“"](.+?)[,]?\s*[”"]\s*,?\s*(.*)$', t)
        if m:
            au, ti, rest = m.groups()
            P.append({'k': 'a', 'r': '', 'y': year_of(rest), 'a': au.strip().rstrip(','), 't': ti.strip().rstrip(','),
                      'v': rest.strip().rstrip('.'), 'u': ''})
        elif re.search(r'20\d\d\.?$', t):
            parts = [x.strip().rstrip('.') for x in t.split(',')]
            P.append({'k': 'a', 'r': '', 'y': year_of(parts[-1]), 'a': parts[0], 't': ', '.join(parts[1:-1]), 'v': '', 'u': ''})
    for k, t, _ in cut(aw, 'Invited Talk', 'Book'):
        p = [x.strip() for x in t.split(',')]
        if len(p) >= 3 and re.fullmatch(r'20\d\d', p[-1]):
            P.append({'k': 'i', 'r': '', 'y': int(p[-1]), 'a': p[0], 't': p[1], 'v': ', '.join(p[2:-1]), 'u': ''})
    for k, t, links in cut(aw, 'Book'):
        m = re.match(r'^(.*?)[,]?\s*[“"](.+?)[”"]\s*,?\s*(.*)$', t)
        if m:
            P.append({'k': 'b', 'r': '', 'y': 0, 'a': m.group(1).strip().rstrip(','), 't': m.group(2).strip(),
                      'v': re.sub(r'\s*\(Link\)', '', m.group(3)).strip(), 'u': links[0] if links else ''})
    return P


# ---------------------------------------------------------------- projects / news / seminars
PROF = {'dhlee': r'Dong[- ]?ho Lee|이동호', 'ghjeong': r'Gwang-?hyeon Jeong|정광현', 'jhlee': r'Jae-?hun Lee|이재훈'}


def prof_key(s):
    for k, rx in PROF.items():
        if re.search(rx, s, re.I):
            return k
    return s.strip()


def projects():
    out = []
    for k, t, _ in body('/projects', 'Projects'):
        m = re.match(r'^\[(\d{4}\.\d{2})\s*[~\-]\s*(\d{4}\.\d{2})\]\s*([^:"“]+?)\s*:\s*[“"](.+?)[”"]\s*(?:\((.*)\))?', t)
        if not m:
            continue
        s, e, ag, ti, ppl = m.groups()
        ag = ag.strip()
        ag = {'National Research Foundation of Korea(NRF)': 'NRF', 'Regional Innovation Strategy (RIS)': 'RIS', 'RF core': 'RFcore',
              '중기부': '중소벤처기업부'}.get(ag, ag)
        # 이름 앞 * = 연구책임자, ** = 공동연구자, 표시 없음 = 참여연구원
        pi, co, pa = '', [], []
        for part in (ppl or '').split(','):
            part = part.strip()
            if not part:
                continue
            if part.startswith('**'):
                co.append(prof_key(part.strip('* ')))
            elif part.startswith('*'):
                pi = prof_key(part.strip('* '))
            else:
                pa.append(prof_key(part))
        out.append([s, e, ag, ti.strip(), pi, co, pa])
    return out


def home():
    b = blocks('')
    news, sem = [], []
    for k, t, _ in b:
        if k == 'T' and t.startswith('[20') and re.match(r'\[20\d\d\.\d\d\]', t):
            for d, txt in re.findall(r'\[(20\d\d\.\d\d)\]\s*(.*?)(?=\s*\[20\d\d\.\d\d\]|$)', t):
                news.append([d, txt.strip()])
    seen = set()
    news = [n for n in news if not (tuple(n) in seen or seen.add(tuple(n)))]
    # [예정일정] 이후의 "월/일 - 제목 (발표자) / 장소" 줄
    try:
        i = next(n for n, x in enumerate(b) if x[1].startswith('[예정일정]'))
    except StopIteration:
        i = None
    if i is not None:
        for k, t, _ in b[i:i + 40]:
            for m in re.finditer(r'(\d{1,2})/(\d{1,2})(?:\s*~\s*(\d{1,2})/(\d{1,2}))?\s*-\s*(.+?)\s*\(([^)]*)\)\s*/\s*([^\n]+?)(?=\s*\d{1,2}/\d{1,2}(?:\s*~\s*\d{1,2}/\d{1,2})?\s*-|$)', t):
                m1, d1, m2, d2, ti, who, room = m.groups()

                def ymd(mo, da):
                    y = TODAY.year
                    cand = dt.date(y, int(mo), int(da))
                    if (cand - TODAY).days < -120:  # 이미 많이 지난 달이면 내년 일정으로 본다
                        cand = dt.date(y + 1, int(mo), int(da))
                    return cand.isoformat()
                a = ymd(m1, d1)
                z = ymd(m2, d2) if m2 else a
                if z < a:
                    z = dt.date(int(a[:4]) + 1, int(m2), int(d2)).isoformat()
                room = re.sub(r'\s*,\s*', '-', room.strip())
                sem.append([a, z, ti.strip(), who.strip(), room])
    return news, sem


# ---------------------------------------------------------------- members / alumni
GROUP = {'PhD Course': '박사과정', 'Ph.D Course': '박사과정', 'Master Course': '석사과정', 'Undergraduate': '학부연구생',
         'Study Group (Undergraduate)': '스터디 그룹'}


def members():
    out, grp = [], None
    b = body('/member', 'Member')
    for n, (k, t, _) in enumerate(b):
        if t in GROUP:
            grp = GROUP[t]; continue
        m = re.match(r'^([가-힣]{2,4})\s*\(([^,]+),\s*([^)]+)\)$', t)
        if m and grp:
            ko, sur, given = m.groups()
            given = given.strip()
            en = given[:1].upper() + given[1:] + ' ' + sur.strip()
            info = ' '.join(x[1] for x in b[n + 1:n + 3])
            ri = re.search(r'Research Interest:\s*(.*?)\s*Laboratory:', info)
            rm = re.search(r'Room\s*([\w-]+),\s*(N\d+)', info)
            topic = (ri.group(1).strip() if ri else '').replace('Not Determined Yet', '미정')
            room = f'{rm.group(2)}-{rm.group(1)}' if rm else ''
            out.append([grp, ko, en, topic, room])
    return out


def alumni():
    out, deg, year = [], None, ''
    D = {"Ph.D Degree": '박사', "Master's Degree": '석사', "Bachelor's Degree": '학사'}
    for k, t, _ in body('/member/alumni', 'Alumni'):
        if t in D:
            deg = D[t]; continue
        m = re.fullmatch(r'\[(20\d\d)\]', t)
        if m:
            year = m.group(1); continue
        m = re.match(r'^([가-힣]{2,4})\s*\(([^)]+)\)\s*/\s*\(([^)]+)\)\s*(.*?)\s*(?:\(site\))?$', t)
        if m and deg:
            ko, en, when, comp = m.groups()
            out.append([deg, year, ko, en.strip(), when.strip(), re.sub(r'\s*\(site\)', '', comp).strip()])
    return out


# ---------------------------------------------------------------- gallery
def gallery(local, extra):
    b = blocks('/gallery')
    i = max(n for n, x in enumerate(b) if x[0] == 'T' and x[1] == 'Gallery')
    events, year, imgs, cap = [], None, [], []

    def close():
        nonlocal imgs, cap
        if cap:
            events.append({'y': year, 'd': cap[0], 't': ' '.join(cap[1:]).strip(), 'src': imgs})
        imgs, cap = [], []
    for k, t, _ in b[i + 1:]:
        if k == 'C':
            continue
        if k == 'T' and re.fullmatch(r'20\d\d', t):
            close(); year = t; continue
        if k == 'I':
            if cap:
                close()
            imgs.append(t); continue
        if t.startswith('교류/산학'):
            continue
        if re.match(r'20\d\d\.\d', t) and cap:
            close()
        cap.append(t)
    close()
    os.makedirs(os.path.join(ROOT, 'gallery'), exist_ok=True)
    out = []
    for e in events:
        if not e['y']:
            continue
        key = e['d']
        files = local.get(key)
        if files is None:  # 새 행사: 공개 사진만 내려받는다
            files = []
            for n, u in enumerate(e['src']):
                u = re.sub(r'=w\d+$', '', u) + '=w1400'
                try:
                    raw = get(u, binary=True)
                    from PIL import Image, ImageOps
                    im = ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert('RGB')
                    im.thumbnail((1400, 1400))
                    name = 'gallery/auto-' + re.sub(r'[^0-9]', '', key)[:8] + f'-{n + 1}.jpg'
                    im.save(os.path.join(ROOT, name), quality=82, optimize=True, progressive=True)
                    files.append([name, im.width, im.height])
                except Exception as ex:  # 403(로그인 필요) 등은 건너뛴다
                    print('  사진 건너뜀', key, n + 1, type(ex).__name__, file=sys.stderr)
            if files:
                local[key] = files
        ev = {'y': e['y'], 'd': e['d'], 't': e['t'], 'i': files}
        ev.update(extra.get(key, {}))
        if ev['i']:
            out.append(ev)
    return out

# ---------------------------------------------------------------- JCR 사분위
def apply_jcr(pubs, table):
    """국제 저널 논문에 JCR 사분위(q)와 기준 연도(qy)를 붙인다. table 은 overrides.json 의 jcr 목록."""
    for x in pubs:
        x.pop('q', None); x.pop('qy', None)
        if x.get('k') != 'j' or x.get('r') != 'i' or not x.get('y') or not x.get('v'):
            continue
        name = re.sub(r'^in\s+', '', x['v'].split(', vol')[0].split(',')[0].strip(), flags=re.I).lower()
        for j in table:
            if re.search(j['match'], name):
                ys = sorted(int(y) for y in j['q'])
                y = x['y'] if str(x['y']) in j['q'] else max([v for v in ys if v <= x['y']] or [0])
                if y:
                    x['q'], x['qy'] = j['q'][str(y)], y
                break
    return pubs


# ---------------------------------------------------------------- main
def main():
    ov = json.load(open(os.path.join(DATA, 'overrides.json'), encoding='utf-8'))
    local_path = os.path.join(DATA, 'gallery_local.json')
    local = json.load(open(local_path, encoding='utf-8'))
    D = {}
    D['pubs'] = publications()
    for x in D['pubs']:  # 수동 보정(예: 출판일이 사이트에 없는 저서)
        x.update(ov.get('pub_fix', {}).get(x['t'], {}))
    apply_jcr(D['pubs'], ov.get('jcr', []))
    D['projects'] = projects()
    for x in D['projects']:  # 수동 보정: 사이트에 이름이 없는 과제의 참여 교수
        if x[3] in ov.get('pj_participants', {}) and not (x[4] or x[5] or x[6]):
            x[6] = ov['pj_participants'][x[3]]
    D['news'], D['sem'] = home()
    D['sem'] = D['sem'] or ov.get('sem_fallback', [])
    M = members()
    for m in M:
        if m[1] in ov.get('member_topic', {}):
            m[3] = ov['member_topic'][m[1]]
    D['members'] = M
    D['alumni'] = alumni()
    D['gallery'] = gallery(local, ov.get('gallery_extra', {}))
    # 안전장치: 파싱 결과가 비정상적으로 줄면 기존 data.js 를 지키고 실패로 끝낸다
    old_p = os.path.join(ROOT, 'data.js')
    if os.path.exists(old_p):
        s = open(old_p, encoding='utf-8').read()
        old = json.loads(s[s.index('window.D=') + 9:].rstrip().rstrip(';'))
        for k in ('pubs', 'projects', 'members', 'gallery'):
            if old.get(k) and len(D[k]) < 0.7 * len(old[k]):
                sys.exit(f'중단: {k} 항목 수가 {len(old[k])} → {len(D[k])} 로 크게 줄었습니다. 사이트 구조가 바뀌었는지 확인하세요.')
    json.dump(local, open(local_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    js = ('/* 자동 생성 파일: scripts/sync.py 가 기존 구글 사이트에서 만든다. 직접 고치지 말고 data/overrides.json 을 고치세요. */\n'
          'window.D=' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n')
    open(old_p, 'w', encoding='utf-8').write(js)
    print({k: len(v) for k, v in D.items()})


if __name__ == '__main__':
    main()
