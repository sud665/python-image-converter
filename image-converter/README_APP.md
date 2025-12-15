# 🍎 macOS 앱 번들 생성 가이드

이 프로젝트를 macOS에서 아이콘을 클릭해서 실행할 수 있는 앱으로 만들 수 있습니다.

## 🚀 빠른 시작

### 1. 앱 번들 생성

터미널에서 다음 명령어를 실행하세요:

```bash
./create_app.sh
```

이 명령어는 `ImageConverter.app` 파일을 생성합니다.

### 2. 앱 실행

생성된 `ImageConverter.app`을 더블클릭하거나:

```bash
open ImageConverter.app
```

### 3. Applications 폴더로 이동 (선택사항)

앱을 영구적으로 사용하려면:

```bash
cp -r ImageConverter.app /Applications/
```

그러면 Launchpad에서도 찾을 수 있습니다.

## 📋 상세 설명

### 앱 번들 구조

```
ImageConverter.app/
├── Contents/
│   ├── Info.plist          # 앱 메타데이터
│   ├── MacOS/
│   │   └── ImageConverter  # 실행 스크립트
│   └── Resources/
│       └── icon.icns       # 아이콘 (선택사항)
```

### 실행 스크립트 동작

1. 프로젝트 루트 디렉토리를 찾습니다
2. 가상환경을 활성화합니다 (있는 경우)
3. Python 경로를 설정합니다
4. `main.py`를 실행합니다

## 🎨 아이콘 추가하기

### 방법 1: .icns 파일 사용

1. 아이콘 이미지를 준비하세요 (PNG, 512x512 권장)
2. 다음 명령어로 .icns 파일 생성:

```bash
# 아이콘 이미지를 icon.png로 저장한 후
iconutil -c icns icon.icns --convert icon.png
```

3. 생성된 `icon.icns`를 `ImageConverter.app/Contents/Resources/` 폴더에 복사

### 방법 2: 온라인 도구 사용

- [CloudConvert](https://cloudconvert.com/png-to-icns) - PNG를 ICNS로 변환
- [iConvert Icons](https://iconverticons.com/) - 온라인 아이콘 변환기

## 🔧 문제 해결

### 앱이 실행되지 않는 경우

1. **권한 확인**:
```bash
chmod +x ImageConverter.app/Contents/MacOS/ImageConverter
```

2. **Python 경로 확인**:
```bash
which python3
```

3. **가상환경 확인**:
```bash
# venv 폴더가 있는지 확인
ls -la venv/
```

### "앱을 열 수 없습니다" 오류

macOS 보안 설정 때문에 발생할 수 있습니다:

1. **시스템 설정 > 개인정보 보호 및 보안** 열기
2. **"ImageConverter" 허용** 클릭

또는:

```bash
# 터미널에서 실행하여 보안 제한 해제
xattr -cr ImageConverter.app
```

## 📦 배포용 앱 만들기 (고급)

독립 실행 파일로 만들려면 `py2app`을 사용할 수 있습니다:

```bash
pip install py2app
py2applet --make-setup main.py
python setup.py py2app
```

## 💡 팁

- 앱 번들을 생성한 후에는 `main.py`를 수정해도 앱을 다시 생성할 필요가 없습니다
- 앱 번들은 단순히 스크립트를 실행하는 래퍼이므로, 프로젝트 파일들이 같은 위치에 있어야 합니다
- 완전히 독립적인 앱을 만들려면 `py2app`이나 `PyInstaller`를 사용하세요

