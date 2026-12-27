# DROID32 — 순수 GitHub Pages v86 웹 에뮬레이터

모바일 우선 모노톤 UI + `copy/v86` WebAssembly 가상머신 + 50MB 청크 로더 + 9p APK 주입 + IndexedDB 스냅샷 저장을 지원하는 순수 정적 웹앱입니다.

## 포함된 파일
- `index.html`: 메인 웹앱 (시스템 테마 자동 인식, 상단 테마/전체화면/설정 버튼, v86 WASM, 9p APK 주입, IndexedDB 캐싱)
- `split_for_gh_pages.py` / `split_for_gh_pages.bat`: 100MB가 넘는 `.iso` / `.img` / `.bin` 파일을 45MB 조각(`chunks/part_*` + `chunks/manifest.json`)으로 자동 분할
- `.github/workflows/deploy.yml`: `main` 브랜치 푸시 시 GitHub Pages 자동 배포
- `coi-serviceworker.js` / `.nojekyll`

## 사용 방법
1. 이 폴더 전체를 GitHub 저장소에 push하고 **Settings → Pages → Source: GitHub Actions**로 설정합니다.
2. **OS 이미지를 GitHub Pages에 내장하고 싶을 때**: 준비한 `android-x86-4.4-r2.iso`(또는 `.img` / `.bin`) 파일을 `split_for_gh_pages.bat` 위에 끌어다 놓은 뒤 `git add -A && git commit -m "Add chunks" && git push` 하면 홈 화면에 **내장 이미지로 바로 부팅** 버튼이 나타납니다.
3. **로컬 파일로 바로 부팅하고 싶을 때**: 청크 없이도 웹앱에서 `.iso` / `.img` / `.bin` 파일을 직접 선택해 부팅할 수 있습니다.
4. **APK 전달**: 웹앱에서 APK를 선택하고 VM 상단 **APK 주입**을 누르면 v86 9p 가상 디스크(`/app.apk`)에 기록됩니다.
