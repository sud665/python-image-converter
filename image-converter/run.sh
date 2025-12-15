#!/bin/bash
# 개발 중 빠른 실행 스크립트
# 코드 변경 후 바로 테스트할 수 있습니다

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "🚀 ImageConverter 실행 중..."
echo ""

# 가상환경 Python 사용
if [ -f "${PROJECT_ROOT}/venv/bin/python3" ]; then
    PYTHON_CMD="${PROJECT_ROOT}/venv/bin/python3"
    echo "✅ 가상환경 Python 사용: ${PYTHON_CMD}"
else
    PYTHON_CMD="python3"
    echo "⚠️  시스템 Python 사용: ${PYTHON_CMD}"
fi

# 작업 디렉토리로 이동
cd "${PROJECT_ROOT}"

# 애플리케이션 실행
"${PYTHON_CMD}" main.py "$@"

