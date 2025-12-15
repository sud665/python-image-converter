#!/bin/bash
# macOS 앱 번들 생성 스크립트

APP_NAME="ImageConverter"
APP_DIR="${APP_NAME}.app"
CONTENTS_DIR="${APP_DIR}/Contents"
MACOS_DIR="${CONTENTS_DIR}/MacOS"
RESOURCES_DIR="${CONTENTS_DIR}/Resources"

# 프로젝트 루트 디렉토리
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "📦 ${APP_NAME} 앱 번들 생성 중..."

# 기존 앱 번들 삭제
if [ -d "${APP_DIR}" ]; then
    echo "기존 앱 번들 삭제 중..."
    rm -rf "${APP_DIR}"
fi

# 디렉토리 구조 생성
mkdir -p "${MACOS_DIR}"
mkdir -p "${RESOURCES_DIR}"

# 실행 스크립트 생성
cat > "${MACOS_DIR}/${APP_NAME}" << 'EOF'
#!/bin/bash
# 앱 실행 스크립트

# 프로젝트 루트 디렉토리 찾기
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APP_DIR="$(cd "${SCRIPT_DIR}/../.." && pwd)"
PROJECT_ROOT="${APP_DIR%/*}"

# 가상환경 Python 경로 설정
if [ -d "${PROJECT_ROOT}/venv" ]; then
    VENV_PYTHON="${PROJECT_ROOT}/venv/bin/python3"
    if [ -f "${VENV_PYTHON}" ]; then
        PYTHON_CMD="${VENV_PYTHON}"
    else
        PYTHON_CMD="python3"
    fi
else
    PYTHON_CMD="python3"
fi

# Python 경로 설정
export PYTHONPATH="${PROJECT_ROOT}:${PYTHONPATH}"

# 작업 디렉토리를 프로젝트 루트로 변경
cd "${PROJECT_ROOT}"

# 애플리케이션 실행
"${PYTHON_CMD}" main.py "$@"
EOF

# 실행 권한 부여
chmod +x "${MACOS_DIR}/${APP_NAME}"

# Info.plist 생성
cat > "${CONTENTS_DIR}/Info.plist" << EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>CFBundleExecutable</key>
    <string>${APP_NAME}</string>
    <key>CFBundleIconFile</key>
    <string>icon</string>
    <key>CFBundleIdentifier</key>
    <string>com.imageconverter.app</string>
    <key>CFBundleName</key>
    <string>${APP_NAME}</string>
    <key>CFBundlePackageType</key>
    <string>APPL</string>
    <key>CFBundleShortVersionString</key>
    <string>1.0.0</string>
    <key>CFBundleVersion</key>
    <string>1</string>
    <key>LSMinimumSystemVersion</key>
    <string>10.13</string>
    <key>NSHighResolutionCapable</key>
    <true/>
    <key>NSPrincipalClass</key>
    <string>NSApplication</string>
</dict>
</plist>
EOF

echo "✅ 앱 번들 생성 완료: ${APP_DIR}"
echo ""
echo "📌 사용 방법:"
echo "   1. ${APP_DIR} 파일을 Applications 폴더로 이동하세요"
echo "   2. Launchpad 또는 Finder에서 실행하세요"
echo ""
echo "💡 팁: 아이콘을 변경하려면 ${RESOURCES_DIR}/icon.icns 파일을 추가하세요"

