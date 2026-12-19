#!/usr/bin/env python3
"""홈페이지에 걸린 바깥 링크(논문 DOI, 학회·기관 사이트 등)가 살아 있는지 확인한다.

- data.js, chips.js, conferences.json, index.html 에 적힌 http(s) 주소를 모두 모은다.
- 결과는 reports/links.md(사람이 읽는 표)와 reports/links.json 에 쓴다.
- '끊김'은 404·410·주소 없음·연결 실패처럼 확실한 것만. IEEE 등 자동 접속을 막는 사이트가
  403·429 를 주면 '확인 불가'로 따로 적는다(대개 브라우저에서는 열림).
- linkcheck.yml 이 매주 돌리고, 월요일 홈페이지 주간 업데이트 작업이 끊긴 링크를 알려 준다.
"""
import concurrent.futures as cf
import json
import os
import re
import ssl
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ['data.js', 'chips.js', 'conferences.json', 'index.html']
SKIP = re.compile(r'^https?://(fonts\.(googleapis|gstatic)\.com|www\.gstatic\.com|www\.w3\.org|schema\.org|'
                  r'hbnu-rf\.github\.io|localhost|gc\.zgo\.at|hbnu-rf\.goatcounter\.com|[^/]*firebase[^/]*|'
                  r'[^/]*googleapis\.com|script\.google\.com)')
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) '
      'Chrome/131.0 Safari/537.36')


def collect():
    found = {}
    for f in FILES:
        s = open(os.path.join(ROOT, f), encoding='utf-8').read()
        for m in re.finditer(r'https?://[^\s"\'<>`)\]\\]+', s):
            u = m.group(0).rstrip('.,;')
            if '${' in u or SKIP.match(u):
                continue
            found.setdefault(u, f)
    return found


def check(u):
    ctx = ssl.create_default_context()
    last = None
    for method in ('HEAD', 'GET'):
        try:
            req = urllib.request.Request(u, method=method, headers={'User-Agent': UA, 'Accept': '*/*'})
            with urllib.request.urlopen(req, timeout=20, context=ctx) as r:
                return 'ok', r.status
        except urllib.error.HTTPError as e:
            last = ('broken' if e.code in (404, 410) else 'unknown', e.code)
            if e.code in (404, 410) and method == 'GET':
                return last
        except Exception as e:  # 주소 없음, 연결 실패, 시간 초과
            last = ('broken' if 'Name or service' in str(e) or 'nodename' in str(e) else 'unknown',
                    type(e).__name__)
    return last


def main():
    urls = collect()
    with cf.ThreadPoolExecutor(8) as ex:
        res = dict(zip(urls, ex.map(check, urls)))
    now = datetime.now(timezone(timedelta(hours=9))).strftime('%Y-%m-%d')
    broken = sorted(u for u, (s, _) in res.items() if s == 'broken')
    unknown = sorted(u for u, (s, _) in res.items() if s == 'unknown')
    out = {'checked': now, 'total': len(res),
           'broken': [{'url': u, 'code': res[u][1], 'file': urls[u]} for u in broken],
           'unknown': [{'url': u, 'code': res[u][1], 'file': urls[u]} for u in unknown]}
    os.makedirs(os.path.join(ROOT, 'reports'), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, 'reports', 'links.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    md = [f'# 링크 점검 ({now})', '', f'전체 {len(res)}개 · 끊김 {len(broken)}개 · 확인 불가 {len(unknown)}개', '']
    md += ['## 끊긴 링크 (고쳐야 함)', ''] + ([f'- {u} ({res[u][1]}, {urls[u]})' for u in broken] or ['- 없음'])
    md += ['', '## 확인 불가 (자동 접속 차단 등, 대개 브라우저에서는 열림)', '']
    md += [f'- {u} ({res[u][1]})' for u in unknown] or ['- 없음']
    open(os.path.join(ROOT, 'reports', 'links.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    print(f'전체 {len(res)} · 끊김 {len(broken)} · 확인 불가 {len(unknown)}')


if __name__ == '__main__':
    main()
