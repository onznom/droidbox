# DROID32 — 레거시 안드로이드 32-bit 웹 가상환경 워크벤치

구버전 안드로이드 SDK 및 32-bit(`armeabi-v7a`, `armeabi`, `x86`) APK 호환성 진단과 로컬 진행 데이터 저장을 위한 정적 웹앱(GitHub Pages 대응)입니다.

## 포함된 파일
- `index.html`: 단일 파일 웹 워크벤치 (외부 CDN 의존성 없음, 모노톤 UI)
- `.github/workflows/deploy.yml`: GitHub Actions 자동 배포 워크플로우
- `coi-serviceworker.js`: 향후 멀티스레드 WASM 엔진 연동 시 `SharedArrayBuffer`를 켜기 위한 선택형 서비스워커
- `.nojekyll`: GitHub Pages에서 Jekyll 빌드를 건너뛰는 설정 파일

## GitHub 업로드 및 자동 배포 방법
1. GitHub에서 새 저장소를 만듭니다 (무료 GitHub Pages 사용 시 **Public** 권장).
2. ZIP 압축을 푼 모든 파일(`index.html`, `.nojekyll`, `coi-serviceworker.js`, `README.md`, `.github/workflows/deploy.yml`)을 저장소에 업로드(또는 `git push`)합니다.
3. 저장소의 **Settings → Pages → Build and deployment → Source**를 **GitHub Actions**로 변경합니다.
4. `main` 브랜치에 push되면 자동으로 배포가 실행되고, 완료 후 `https://<아이디>.github.io/<저장소명>/`에서 접속할 수 있습니다.

## 참고 (GitHub Pages 환경 한계와 대응)
- **업로드/진행 데이터**: GitHub Pages는 정적 호스팅이므로 업로드한 APK와 진행 데이터는 서버가 아닌 **사용자 브라우저의 IndexedDB**에만 저장됩니다. 기기/브라우저 이동 시 앱 내 **JSON 백업/복원** 기능을 사용하세요.
- **실제 32-bit APK 바이너리 구동**: 브라우저 단독으로 완전한 ARMv7/Dalvik OS를 실행하는 데에는 성능·메모리 한계가 있습니다. 추후 `v86`(Android-x86)이나 `QEMU-wasm` 엔진을 연결하려면 `index.html` `<head>`에 `<script src="coi-serviceworker.js"></script>`를 추가해 `crossOriginIsolated`를 활성화하거나, 로컬/원격 `Waydroid`/`Redroid` 브릿지 서버를 연결하는 구조를 권장합니다.
