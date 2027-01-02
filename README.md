# 디지털 암실 · DIGITAL DARKROOM

사진 한 장을 올리면 클래식 필름 16종(Kodak Portra 400, Gold 200, Fuji Superia 400, Ektar 100,
Fujifilm Pro 400H, CineStill 800T, Kodachrome 64, Velvia 50, Ektachrome E100, HP5 Plus, Tri-X 400,
T-Max 400·100, FP4 Plus, Acros II, Delta 3200)으로 현상하는 브라우저 전용 웹 앱입니다.
시네마 무드 17종(Chungking 1994 · Hong Kong 2000 · Aug Christmas · Love Letter 1995 · Montmartre 2001 · Y2K Digicam 2003 · Seoul Rain 2003 · Sun-Faded SX · Super 16 Soft · Budapest 2014 · Portland 2012 · Disposable 1998 · Paris 1960 · Tokyo 1997 · LA 1994 · ROME 1953 · Vienna 1995)과 거장 스페셜 필터 6종(ADAMS 1941 · BRESSON 1932 ·
MORIYAMA 1971 · SALGADO 1993 · LEITER 1957 · EGGLESTON 76), 특수효과 10종(CHERRY CANOPY · ORANGE SKY · SILENT 1922 무료 / WHITE FOREST · VIOLET MEADOW · SUNBURN 25 · X-PRO NEON · PRUSSIAN 1843 · GUNMETAL 1864 · SILVER NOIR 프로), 한국 전통 '종묘의 밤' 1종까지 총 50종을 베이스 필름 위에 겹쳐 쓸 수 있습니다.
실제 암실 11단계 애니메이션, 35mm 필름 프레임·시그니처·순우리말·세로 4컷(인생네컷) 스트립 프레임, 최대 24컷 밀착 인화지, 닮은 거장 사진작가 매칭을 제공합니다.
설치 없이 무료로 1장까지 쓸 수 있고, 사진은 서버로 전송되지 않으며(모두 브라우저 안에서 처리, Content-Security-Policy 메타 태그로 외부 업로드를 차단하고 connect-src는 GA4 도메인만 허용), 저장 파일에는 원본 EXIF·촬영 위치(GPS)가 남지 않습니다.

- 배포 주소: https://callest2017-dev.github.io/Digital-darkroom/
- ⚠️ GitHub Pages 소스 브랜치는 **`gh-pages`** — `main`에만 푸시하면 라이브가 바뀌지 않는다. 커밋 후 `git push origin main` 과 `git push origin main:gh-pages` 를 함께 한다.
- 구성: `index.html` (단일 파일, 외부 라이브러리 없음), `og-cover-v2.png` (공유 카드 이미지),
  `llms.txt` (AI 검색·LLM용 서비스 요약), `robots.txt`·`sitemap.xml` (검색 크롤러용), `samples/` (모바일 랜딩 샘플 2종)
- 언어: 한국어 / 日本語 / English / 繁體中文 · `?lang=zh-TW`(zh-Hant·zh-HK 포함)로 고정 가능
- 공유 카드용 언어 주소: `/zh-TW/` · `/en/` · `/ja/` — 각 폴더의 `index.html`은 그 언어 OG 태그만 담은 정적 스텁이고,
  크롤러에게는 200 OK로 그 언어 카드를 주며 사람 브라우저는 `../?lang=xx`로 즉시 넘긴다.
  스텁은 `work/og-lang-pages-20261215/gen_pages.py`에서 생성한다(앱 본문을 복사하지 않아 고칠 곳이 한 곳뿐).
