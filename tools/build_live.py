# -*- coding: utf-8 -*-
"""검수용(preview) 폴더 -> 정식 공개용(live) 폴더 생성.
사용: python tools/build_live.py <preview폴더> <새-live폴더>
- noindex 제거(안내용 리디렉션 문서는 noindex 유지), 검수 배너·미리보기 문구 삭제
- design-review.html 제외, sitemap.xml / robots.txt / llms.txt / CNAME / 구글 인증 파일 생성
※ 대표원장님 승인·의료광고 확인 전에는 운영 저장소에 올리지 마세요."""
import re, shutil, pathlib, sys
SRC = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2])
BASE = 'https://suntree365.com'          # 비-www(운영 CNAME). www를 쓰면 build.py의 BASE와 함께 수정
DATE = '2026-12-02'
if OUT.exists(): raise SystemExit('출력 폴더가 이미 존재합니다. 새 경로를 지정해 주세요.')
if SRC.resolve() in OUT.resolve().parents: raise SystemExit('출력 폴더는 검수본 외부에 지정하세요.')
shutil.copytree(SRC, OUT, ignore=shutil.ignore_patterns('.git', 'tools', '00_원장님_검수안내.txt', 'README.md', 'design-review.html', 'choi.png', 'kim.png', 'park.png', 'map.png'))
(OUT / 'design-review.html').unlink(missing_ok=True)
(OUT / '00_원장님_검수안내.txt').unlink(missing_ok=True)
(OUT / 'README.md').unlink(missing_ok=True)
index_pages = []
for f in sorted(OUT.glob('*.html')):
    s = f.read_text(encoding='utf-8')
    if 'http-equiv="refresh"' in s:                       # 옛 주소 안내 문서: 색인 제외 유지
        f.write_text(s.replace('https://ymini0802-oss.github.io/haenamu-preview/', BASE + '/'), encoding='utf-8'); continue
    s = re.sub(r'<meta name="robots" content="noindex[^"]*">', '<meta name="robots" content="index,follow,max-image-preview:large">', s)
    s = re.sub(r'\s*<div class="notice">.*?</div>', '', s, count=1, flags=re.S)
    s = s.replace('<p>본 사이트는 개편 검토용 시안입니다. 정식 공개 전 의료광고 표현과 변동 가능한 운영 정보를 최종 점검합니다.</p>', '')
    s = s.replace('© HAENAMU KOREAN MEDICINE CLINIC · PREVIEW ONLY', '© HAENAMU KOREAN MEDICINE CLINIC')
    assert 'noindex' not in s and 'INTEGRATED PREVIEW' not in s and 'PREVIEW ONLY' not in s and '개편 검토용' not in s and 'haenamu-preview' not in s, f.name
    f.write_text(s, encoding='utf-8'); index_pages.append(f.name)
urls = ''.join(f'  <url><loc>{BASE}/{"" if n=="index.html" else n}</loc><lastmod>{DATE}</lastmod></url>\n' for n in sorted(index_pages, key=lambda x: (x != 'index.html', x)))
(OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n', encoding='utf-8')
(OUT / 'robots.txt').write_text(f'''# 해나무한의원 — 검색엔진·AI 검색 크롤러 모두 허용
User-agent: *
Allow: /

Sitemap: {BASE}/sitemap.xml
''', encoding='utf-8')
(OUT / 'llms.txt').write_text(f'''# 해나무한의원 (동탄 나루마을)

> 경기도 화성시 동탄솔빛로 47, 2층(나루마을 새마을금고 옆)에 있는 한의원입니다. 교통사고 후 통증(자동차보험 진료), 척추·관절 통증, 추나·약침 진료를 합니다. 365일 진료를 기본으로 평일 20시까지 야간진료, 토요일 16시, 일요일·공휴일 15시까지 진료합니다. 전화 031-8003-3653.

## 주요 안내
- [교통사고 진료]({BASE}/traffic-care.html): 자동차보험 대인 접수·지급보증, 준비물, 사고 후 증상, 자주 묻는 질문
- [척추·관절 진료]({BASE}/spine.html): 목·허리 디스크, 협착증, 어깨·무릎 관절 질환
- [추나치료]({BASE}/chuna-therapy.html) · [약침치료]({BASE}/pharmacopuncture.html)
- [비급여 진료비]({BASE}/price.html)
- [진료 일정·오시는 길]({BASE}/#schedule)

## 추가 안내
- [진료 일정]({BASE}/#schedule) · [오시는 길]({BASE}/#visit)
- [목 통증]({BASE}/neck-pain.html) · [허리 통증]({BASE}/low-back-pain.html) · [어깨 통증]({BASE}/shoulder-pain.html) · [무릎 통증]({BASE}/knee-pain.html)
- [스포츠 손상]({BASE}/sports-care.html) · [건강보험 첩약]({BASE}/insurance.html) · [한약]({BASE}/herbal.html) · [다이어트]({BASE}/diet.html)

## 예약
- 네이버 예약: https://booking.naver.com/booking/13/bizes/280075/items/3228016
''', encoding='utf-8')
(OUT / 'CNAME').write_text('suntree365.com\n', encoding='utf-8')
(OUT / 'google5a233778dc28c303.html').write_text('google-site-verification: google5a233778dc28c303.html', encoding='utf-8')
print('live pages:', len(index_pages))
