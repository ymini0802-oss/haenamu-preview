# 해나무한의원 통합 개발 미리보기 — 검수 안내

## 구현
- 메인: 핵심 진료, 의료진, 기타 진료, 진료 일정, 진료시간, 예약, 주소·주차, FAQ를 원페이지에서 확인
- 진료 상세 10개: 목·허리, 어깨·무릎, 손목·발목, 사고·운동 손상, 추나, 약침·초음파, 한약, 꽃길 다이어트, 공진단, 소화불편·두통·어지럼증
- 의료진 상세 3개: 김성수, 최영재, 박세운
- 비급여 진료비 안내 1개, 동선·모바일·예약 링크 및 기본 접근성 개선
- 일정 관리: 루트의 `schedule.json`에서 `month`, `weekly`, `overrides` 수정. 표준 진료 요일은 정적 HTML에도 남겨 JS 오류 시 표시합니다.
- 배포 파일의 `noindex`는 미리보기 검색 노출 방지용으로 설정되어 있습니다. 완전한 비공개 기능은 아닙니다.

## 대표원장님 검수 필요
1. 모든 의료진 학위·경력·자격 표기와 현재 재직 정보. 특히 APCA, RMSK 한글 번역과 자격 명칭은 원장 검수 필수.
2. 진료 내용과 시술 설명, 치료방법 관련 의료광고 준수 여부.
3. 진료 시간, 토요일·일요일·공휴일 운영, 접수 마감, 월별·임시 진료 일정.
4. 주차 지원 조건과 비급여 수가표 금액·항목, 요금 공지 의무.
5. 의료진 이미지·클리닉 이미지의 저작권 및 공개 동의.

## 정식 배포 전 기술 작업
- `noindex,nofollow,noarchive` 해제, 공개 도메인의 고유 canonical/OG 주소 설정.
- `sitemap.xml`/루트 `robots.txt` 공개 도메인 기준 생성 후 네이버 서치어드바이저·구글 서치콘솔 점검.
- 의료기관 구조화 데이터 값과 개별 페이지 제목·설명 검토.
- 404/없는 이미지, 모바일 레이아웃, HTML 유효성, 예약·지도·전화 링크, 접근성, PageSpeed 수동 확인.
- 실제 운영 사이트 `suntree365/suntree365.github.io`에 대한 수정은 대표원장님 승인 후 별도 진행.


## 2026-11 homepage restructuring
- Main pages include index.html, spine.html, chuna-therapy.html, pharmacopuncture.html, diet.html, herbal.html and price.html.
- Legacy nine URLs are lightweight redirect documents for previously shared links, not substantive separate pages.
- All doctors' qualification summaries and major experience now shown on the homepage. Verify credentials and current wording before public deployment.
- All old links route to the consolidated topic sections, preserving bookmarked paths.
- Schedule JSON remains maintained independently. Preview meta robots noindex stays enabled.
- Check published GitHub Pages behavior and clinical advertising/legal compliance before launch.

## 2026-12-02 v4 (Claude v3 기반)
- 의료광고 문구, 의료진 학력·자격, 진료·치료 설명, 가격 데이터는 사용자 요청에 따라 변경하지 않음.
- 빠른 진료·일정·오시는 길 메뉴, 교통사고 FAQ 우선순위, 진료별 요약 카드, 모바일 가격표, 고정 전화/예약, 관련 공공기관 자료 링크 추가.
- 14개 주요 페이지의 canonical, 고유 title/description, OG, BreadcrumbList, 동일 MedicalClinic/WebSite ID 및 실제 대표 네이버 플레이스 URL을 정리. 미리보기 24개 HTML의 noindex 유지.
- 학술 연구와 의료진 정보는 그대로 유지. 페이지 업데이트 날짜는 기술적 수정일이며 의학적 검토일이 아님. 의료진 승인 후 실제 검토자·검토일 별도 입력.
- `schedule.json`: `month`는 YYYY-MM, `confirmed`는 실제 운영 일정 승인 후 true로 변경. `weekly`의 0~6은 일~토. `overrides`는 날짜(YYYY-MM-DD)와 doctors 배열·note·선택적 hours(실제 진료 및 접수 시간 안내 문자열). 지난 월 또는 미승인 자료는 오늘 원장명을 노출하지 않고 전화 확인 안내. 기존 11월 자료의 날짜는 임의 변경하지 않음.
- `booking-routes.json`: 일반 예약은 기존 공식 네이버 예약 링크. 각 진료 항목의 실제 전용 예약 URL이 개설되고 검증된 후 routes의 해당 항목에 입력. null이면 기존 예약 링크 유지. 타 업체 URL은 적용하지 않음. 네이버 예약 상세에서 공휴일 16:00 표기, 홈페이지는 15:00 표기이므로 실제 공휴일 운영시간 확인 및 외부 프로필 수정 필요.
- 클릭 측정: 예약/전화 종류만 로컬 이벤트 `haenamu:visit-click`로 발행. 외부 분석 태그·환자정보 송신 없음. 분석 도구는 의료기관 개인정보 검토 및 실제 계정 연동 뒤 필요한 범위만 수집. 클릭은 예약 완료와 다름.
- 정식 공개용 파일은 `tools/build_live.py`로 별도 새 폴더에 생성. 대표원장 승인 전 실제 운영 홈페이지에 업로드 금지. 공개 후 Search Console/서치어드바이저 사이트맵 제출 및 색인 확인. 직접 확인한 예약·지도 링크 외 계정 설정은 변경하지 않음.
