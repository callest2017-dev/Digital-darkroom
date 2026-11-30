# 디지털 암실 배포 메모

- 라이브: https://callest2017-dev.github.io/Digital-darkroom/  (대문자 Digital-darkroom — 소문자는 404)
- 저장소: https://github.com/callest2017-dev/Digital-darkroom (public)
- Pages 소스: `gh-pages` 브랜치 `/` (legacy 빌드). GitHub이 이 브랜치 첫 푸시 때 자동 활성화했다.
- 고칠 때: 이 폴더의 `index.html` / `og-cover.png` 수정 → 커밋 → **main과 gh-pages 두 브랜치 모두 푸시**
  (Pages는 gh-pages에서 서빙, main은 원본 보관).
      git add -A && git commit -m "..." && git push origin main
      git branch -f gh-pages main && git push origin gh-pages
- 주의: Pickle GitHub 앱에는 administration/pages/workflows 권한이 없다.
  · 저장소 생성·이름 변경·Pages 설정 변경은 API로 403 → 사용자가 github.com에서 해야 한다.
  · `.github/workflows/*.yml` 파일은 푸시가 거부된다(workflow 파일 쓰기 권한 없음).
  · 저장소를 지우면 Pages도 내려가고, 다시 살리려면 gh-pages 브랜치를 다시 푸시하면 된다.
- 공유 카드: og:image / twitter:image 는 절대 URL `https://callest2017-dev.github.io/Digital-darkroom/og-cover.png`.
- 방문자 통계: GA4 측정 ID `G-W1395YERLZ` (`<head>`의 gtag.js + config, 이벤트 `develop_start`·`download_photo`·`contact_sheet_download`). 원본은 `work/film-lab-prototype/template.html` — 이 html을 재생성할 때 gtag 블록과 `track()` 헬퍼·이벤트 3줄을 빠뜨리지 말 것.
