# HBNU-RF Group 홈페이지

국립한밭대학교 RF 연구실 홈페이지입니다. 주소: https://hbnu-rf.github.io

## 주소와 언어
- 메뉴마다 주소가 있습니다: `/research/`, `/chips/`, `/people/`, `/ghjeong/` 등. 영어는 앞에 `/en`을 붙입니다(`/en/chips/`). 예전 `#research` 주소도 자동으로 새 주소로 바뀝니다.
- 원본은 `index.html` 하나입니다. 메뉴별 폴더(`research/`, `en/` 등)와 `sitemap.xml`, `robots.txt`는 `scripts/build_pages.py`가 만들며, `index.html`을 고쳐 올리면 GitHub Actions(`pages.yml`)가 자동으로 다시 만듭니다. 폴더 안 파일은 직접 고치지 마세요.
- 영어 문구는 `en.js`의 표에 있습니다. 표에 없는 한국어(새 소식 등)는 영어 화면에서도 한국어로 보입니다.

## 내용이 바뀌는 방식
- 매주 월요일 새벽 3시경, GitHub Actions(`.github/workflows/sync.yml`)가 기존 구글 사이트(https://sites.google.com/view/hbnu-rf)의 공개 페이지를 읽어 `data.js`를 새로 만듭니다.
  - 가져오는 항목: 논문·학회·특허·수상·초청강연·저서, 과제, 소식, 세미나 일정, 구성원, 졸업생, 갤러리 행사
  - 바로 반영하려면 저장소의 **Actions → 기존 구글 사이트와 동기화 → Run workflow**를 누르세요.
- 구글 사이트 구조가 바뀌어 항목 수가 크게 줄면 동기화가 멈추고 기존 내용을 지킵니다(Actions 탭에 실패로 표시).

## 손으로 관리하는 것
- `data/overrides.json`: 자동 동기화 뒤에 덮어쓰는 값(학생 연구 분야 수정, 갤러리 외부 링크, 세미나 예비 일정 등)
- `data/gallery_local.json` + `gallery/`: 갤러리 사진. 로그인해야 보이는 구글 사이트 사진은 자동으로 못 가져오므로, 원본을 `gallery/`에 넣고 이 파일에 등록합니다.
- `photos/`: 교수(`photos/교수키.jpg`)·학생(`photos/members/영문이름.jpg`) 사진
- `index.html`: 연구 분야 설명, 교수 경력 등 페이지 문구
