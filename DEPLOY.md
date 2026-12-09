# 디지털 암실 배포 메모

- 라이브: https://callest2017-dev.github.io/Digital-darkroom/  (대문자 Digital-darkroom — 소문자는 404)
- 저장소: https://github.com/callest2017-dev/Digital-darkroom (public)
- Pages 소스: `gh-pages` 브랜치 `/` (legacy 빌드). GitHub이 이 브랜치 첫 푸시 때 자동 활성화했다.

## 고치는 방법 (2026-12-02부터 스크립트로 통일)

`index.html`은 손으로 고치지 않는다. 원본은 `work/film-lab-prototype/` 이다.

```
cd work/film-lab-prototype
python3 build.py          # data.js + i18n.json + 인증코드 해시 → film-lab.html / dist/index.html
python3 deploy_pages.py   # dist/index.html → ../digital-darkroom-pages/index.html (canonical·og:url·절대 og:image 재적용)
cd ../digital-darkroom-pages
git add -A && git commit -m "..."
git push origin main
git push origin main:gh-pages -f     # Pages는 gh-pages에서 서빙, main은 원본 보관
```

- 푸시 후 GitHub Pages 빌드에 40~60초 걸린다. 브라우저에서 확인할 때는 `?v=아무거나` 를 붙여 캐시를 피한다.
- GitHub 앱 권한 주의: Pickle GitHub 앱에는 administration/pages/workflows 권한이 없다.
  · 저장소 생성·이름 변경·Pages 설정 변경은 API로 403 → 사용자가 github.com에서 해야 한다.
  · `.github/workflows/*.yml` 파일은 푸시가 거부된다(workflow 파일 쓰기 권한 없음).
  · 저장소를 지우면 Pages도 내려가고, 다시 살리려면 gh-pages 브랜치를 다시 푸시하면 된다.

## 주의 (2026-12-09 밤)

- 지금 라이브 `index.html`이 `work/film-lab-prototype/template.html`보다 앞서 있다(프리셋 16종 팩·결제 채널 카드·본문 하단 상시 카드가 템플릿에는 없다). 이 상태에서 `build.py` → `deploy_pages.py`를 그대로 돌리면 그 변경이 지워진다. 재빌드 전에 템플릿을 라이브와 맞출 것.

## 무엇이 어디에 있나

| 파일 | 내용 |
|---|---|
| `work/film-lab-prototype/template.html` | 앱 원본 (CSS·마크업·JS 전부) |
| `work/film-lab-prototype/data.js` | 필름 16종 데이터(LUT·태그·스펙)·샘플 이미지 |
| `work/film-lab-prototype/i18n.json` | **KO/JA/EN 사전** — UI 문구, 필름 16종 태그·설명, 거장 16명, 암실 11단계, 샘플·그룹 이름 |
| `work/digital-darkroom-kmong/codes-hashes.json` | 24컷 롤 패스 인증코드 SHA-256 앞 16자리 (사이트에 인라인되는 것) |
| `work/digital-darkroom-kmong/codes.txt` | 평문 인증코드 50개 — **외부 공개 금지** |
| `work/digital-darkroom-kmong/gen_codes.py` | 코드 추가 발급기 |
| `work/digital-darkroom-kmong/kmong-gig-guide.md` | 크몽 등록 문구·구매자 안내·운영 절차 |

## 롤 패스 / 무료 체험 (2026-12-02 추가)

- 무료 체험 5장(2026-12-09 3장에서 확대) → 소진 시 모달 → 24컷 롤 패스(5,000원 · 크몽 #901115) 구매 또는 인증코드 입력 → 24컷 충전.
- 저장은 `localStorage` 키 `dd-rollpass-v1` (`freeUsed`, `cuts`, `used` 해시 배열).
- **저장 1회 = 1컷**
  - 한 장 현상 PNG/JPG 저장: 롤 패스 컷 → 없으면 무료 체험 5장 순서로 차감.
  - **밀착 인화지 저장도 1회 = 1컷 차감**(2026-12-09 추가, `exportSheet`의 `chargeExport()`), 롤 패스 잔여 컷에서 빠진다. 잔여 0컷이면 크몽 #901115 페이월 모달.
  - 무료 체험 컷으로 인화지를 저장할 수는 없다(`SHEET_WITH_FREE_TRIAL = false` — 무료 1장으로 24컷 인화지를 받는 셈이 되어 유료 가치가 무너지기 때문). 열어야 하면 `template.html`의 이 상수만 `true`로 바꾼다.
  - 인화지 탭 `#sheetCutNote`에 `밀착 인화지 저장 시 1컷이 차감됩니다`(KO/EN/JA) 표기.
- 인증코드는 사이트에 **해시만** 들어간다. 코드를 추가·교체하면 `build.py`가 읽는 `codes-hashes.json`을 갱신하고 재배포할 것. 이미 판매한 코드는 목록에서 지우지 말 것.
- 구매 버튼 주소: `template.html`의 `PASS.kmongUrl` (현재 `https://kmong.com/gig/901115` — 크몽 #901115, 2026-12-09 승인·판매중. 가격 5,000원·24컷).
- 언어가 ja/en이면 크몽 대신 "코드 입력"을 주 동선으로 보여 주고 PayPal 준비 중 안내를 띄운다.

## 다국어 (2026-12-02 추가)

- 헤더 오른쪽 `한국어 / 日本語 / English`. 선택값은 `localStorage` 키 `dd-lang`, 없으면 `navigator.language`로 감지(ko/ja 아니면 en).
- 정적 마크업은 `I18N.ui` 사전(한국어 원문을 키로 사용)을 DOM 워커가 치환하고, 문장이 섞인 블록은 `data-i18n-html` 속성으로 통째로 바꾼다.
- 동적 부분(필름 카드·큐레이터 노트·패스바·모달)은 `T()` / `L3()` / `stockText()` / `masterText()` 로 렌더 시점에 언어를 고른다.
- 새 문구를 추가하면 `i18n.json` 에 `"한국어 원문": ["日本語", "English"]` 를 넣거나 코드에서 `T('...')`/`L3(ko, ja, en)`을 쓴다.
- 페이지 제목·meta description은 `I18N.meta` 에서 언어별로 바뀐다(og:title/og:description은 정적).

## 기타

- **비포/애프터 분할 비교**(기존 방식 · 2026-12-09 HTML 오버레이 시도 후 원복): 비교선은 `paintView()`가 `composeInto({divider: state.view==='split'})`로 **캔버스에 직접** 그린다(세로선 + 작은 `◀▶` 원). 라벨은 `BEFORE` / 필름명(`#tagAfter`). 기본 `state.view='split'`, `split=0.5`.
  - 조작: `#frame` 안을 좌우로 드래그(pointer events). `#frame`은 `touch-action:none`(사진 위 세로 스크롤은 페이지로 넘어가지 않는다 — 기존 동작).
  - 보기 모드는 `원본 / 분할 비교 / 결과` 토글(`#seg`)로 전환. 내보내기 이미지에는 비교선이 들어가지 않는다(`exportSingle`의 `divider:false`).
  - 2026-12-09 HTML 오버레이·자동 split·힌트 칩 버전은 사용자 요청으로 되돌렸다. 참고용 원본은 `work/darkroom-compare-20261209/template.slider-overlay-737dcdc.html`.
- 공유 카드: og:image / twitter:image 는 절대 URL `https://callest2017-dev.github.io/Digital-darkroom/og-cover.png`.
- 방문자 통계: GA4 측정 ID `G-W1395YERLZ` (`<head>`의 gtag.js + config). 이벤트: `develop_start`, `download_photo`, `contact_sheet_download`, `paywall_view`, `pass_buy_click`, `pass_code_open`, `pass_code_redeemed`, `pass_code_fail`, `pass_cut_used`, `free_trial_used`, `lang_change`, `film_select`(`film_id`·`film_name`·`film_type`·`film_iso`·`source`), `contact_sheet_open`(`cut_count`·`film_stock`·`from`), `photo_pick_open`(`from: hero`). `template.html`을 재생성할 때 gtag 블록과 `track()` 헬퍼를 빠뜨리지 말 것.
- 배포 전 확인: 사이트는 WebGL을 쓰므로 헤드리스 확인 시 실제 변환까지 보려면 브라우저에서 직접 클릭해야 한다(코드 NaN 오류는 콘솔에서 확인).

## 2026-12-09 밤 — 롤 패스 검로드($5) · PC 2열 균형

- 검로드 상품 `Digital Darkroom — 24-Cut Film Roll Pass (High-Res & Contact Sheet)` 공개: `https://callest.gumroad.com/l/digital-darkroom-24-pass` ($5, 라이선스 키 자동 발급, PDF 가이드 1개, 환불 없음 + 미사용 키 7일 메일 환불).
- `PASS.gumroadUrl` 을 채우면 결제 모달에 검로드 카드가 크몽과 나란히 선다(주소를 비우면 크몽만).
- 인증코드: 크몽 코드는 `PASS_CODE_HASHES`(SHA-256 앞 16자리)로, 검로드 라이선스 키는 `^[A-F0-9]{8}-[A-F0-9]{8}-[A-F0-9]{8}-[A-F0-9]{8}$` 형식으로 인정한다. 둘 다 `passStore.used` 해시로 재사용을 막는다.
  - 형식만 보는 검증이라 키를 찍어 맞히면 통과할 수 있다. 실제 검증이 필요해지면 Gumroad `v2/licenses/verify`(product_id `WPJ_tJnmUogTWK4g7Hj2NA==`)를 프록시로 붙일 것.
- PC 2열: `main > .stagecol`(예시사진·아날로그 디테일·프리셋 팩) + `aside.panel`(필름 스톡·프레임·저장). 940px 이하에서는 `.stagecol{display:contents}` + `order` 로 사진 → 패널 → 디테일 → 프리셋 순서를 유지한다.
