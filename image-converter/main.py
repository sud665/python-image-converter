#!/usr/bin/env python3
"""
Image Converter - Main Entry Point
이미지 변환기 애플리케이션의 메인 진입점

Python의 진입점(Entry Point) 개념:
- Node.js의 package.json "main": "index.js"와 유사한 역할
- JavaScript: require('./index.js') 또는 import from './index.js'
- Python: python main.py 또는 from main import main

차이점:
- Node.js: package.json에서 진입점 정의, module.exports 사용
- Python: __name__ == "__main__" 패턴으로 직접 실행 여부 확인
- Node.js: ES6 modules (import/export) 또는 CommonJS (require/module.exports)
- Python: import 시스템, __init__.py로 패키지 정의

실행 방법:
- Node.js: npm start 또는 node index.js
- Python: python main.py 또는 python -m image_converter
"""

import sys
import os
import logging
from pathlib import Path

# 프로젝트 루트 경로를 sys.path에 추가 (Node.js의 require() 경로 해결과 유사)
current_dir = Path(__file__).parent
if str(current_dir) not in sys.path:
    sys.path.insert(0, str(current_dir))

# 프로젝트 모듈 import
from src.gui.main_window import ImageConverterApp
from src.utils.logger import setup_application_logger

def setup_environment():
    """
    애플리케이션 환경을 설정합니다
    Node.js의 dotenv.config()나 환경 설정과 유사한 역할
    
    Returns:
        logging.Logger: 설정된 로거
    """
    # 필요한 디렉토리 생성 (Node.js의 fs.mkdirSync()와 유사)
    directories = ["logs", "output", "assets"]
    for directory in directories:
        dir_path = Path(directory)
        dir_path.mkdir(exist_ok=True)
    
    # 로거 초기화 (Node.js의 winston 설정과 유사)
    try:
        # 개발 환경에서는 DEBUG 레벨, 배포 환경에서는 INFO 레벨
        log_level = logging.DEBUG if os.getenv("DEBUG") else logging.INFO
        
        logger = setup_application_logger(
            level=log_level,
            console=True,     # 콘솔 출력 (Node.js의 console.log와 유사)
            file_logging=True # 파일 로깅 (Node.js의 winston.transports.File과 유사)
        )
        
        logger.info("🚀 Image Converter 애플리케이션 초기화")
        logger.info(f"📁 작업 디렉토리: {Path.cwd()}")
        logger.info(f"🐍 Python 버전: {sys.version}")
        
        return logger
        
    except Exception as e:
        print(f"⚠️ 로거 설정 실패: {e}")
        print("기본 로깅으로 계속 진행합니다...")
        return logging.getLogger(__name__)

def check_dependencies():
    """
    필수 의존성을 확인합니다
    Node.js의 package.json dependencies 체크와 유사
    
    Returns:
        bool: 의존성 확인 성공 여부
    """
    try:
        # PIL(Pillow) 확인 (Node.js의 require() 실패 체크와 유사)
        from PIL import Image
        
        # tkinter 확인 (Python 기본 GUI 라이브러리)
        import tkinter as tk
        
        return True
        
    except ImportError as e:
        print(f"❌ 필수 의존성이 누락되었습니다: {e}")
        print("다음 명령어로 의존성을 설치하세요:")
        print("pip install -r requirements.txt")
        return False

def handle_command_line_args():
    """
    명령줄 인자를 처리합니다
    Node.js의 process.argv 처리와 유사
    
    Note:
        향후 CLI 기능 확장을 위한 준비
        예: python main.py --batch --format=PNG --quality=90 input_folder/
    """
    # 간단한 도움말 처리 (Node.js의 yargs나 commander.js와 유사)
    if len(sys.argv) > 1:
        if sys.argv[1] in ["-h", "--help"]:
            print("""
🖼️ Image Converter - 이미지 변환 도구

사용법:
    python main.py              GUI 모드로 실행
    python main.py --help       이 도움말 표시

GUI 모드:
    - 파일 선택 및 드래그 앤 드롭
    - 다양한 포맷 지원 (JPEG, PNG, BMP, TIFF, GIF, WEBP, ICO)
    - 품질 설정 및 일괄 변환

지원 포맷:
    입력: JPG, PNG, BMP, TIFF, GIF, WEBP, ICO 등
    출력: JPEG, PNG, BMP, TIFF, GIF, WEBP, ICO

예제:
    python main.py              # GUI 실행
            """)
            sys.exit(0)
        elif sys.argv[1] in ["-v", "--version"]:
            print("Image Converter v1.0.0")
            sys.exit(0)

def main():
    """
    메인 애플리케이션 실행 함수
    Node.js의 main() 함수나 app.listen()과 유사한 역할
    
    JavaScript 예시:
    ```javascript
    // Node.js index.js
    const express = require('express');
    const app = express();
    
    function main() {
        try {
            app.listen(3000, () => {
                console.log('🚀 서버가 시작되었습니다');
            });
        } catch (error) {
            console.error('❌ 서버 시작 실패:', error);
            process.exit(1);
        }
    }
    
    if (require.main === module) {
        main();
    }
    ```
    """
    try:
        # 1. 명령줄 인자 처리 (Node.js의 process.argv 처리와 유사)
        handle_command_line_args()
        
        # 2. 의존성 확인 (Node.js의 package.json dependencies 체크와 유사)
        if not check_dependencies():
            sys.exit(1)
        
        # 3. 환경 설정 및 로거 초기화 (Node.js의 dotenv + winston 설정과 유사)
        logger = setup_environment()
        
        # 4. GUI 애플리케이션 생성 및 실행
        logger.info("🎯 GUI 애플리케이션 시작")
        
        app = ImageConverterApp()
        app.run()  # tkinter 이벤트 루프 시작 (Node.js의 app.listen()과 유사)
        
        logger.info("👋 애플리케이션 정상 종료")
        
    except KeyboardInterrupt:
        # Ctrl+C 처리 (Node.js의 process.on('SIGINT')와 유사)
        print("\n🛑 사용자에 의한 종료")
        sys.exit(0)
        
    except ImportError as e:
        # 모듈 import 오류 (Node.js의 MODULE_NOT_FOUND와 유사)
        print(f"❌ 모듈 import 오류: {e}")
        print("필요한 패키지를 설치해주세요: pip install -r requirements.txt")
        sys.exit(1)
        
    except Exception as e:
        # 기타 예상치 못한 오류 (Node.js의 uncaughtException과 유사)
        print(f"💥 예상치 못한 오류가 발생했습니다: {e}")
        print("로그 파일을 확인하거나 개발자에게 문의하세요.")
        
        # 로거가 설정되었다면 로그에도 기록
        try:
            logger = logging.getLogger(__name__)
            logger.critical(f"치명적 오류: {e}", exc_info=True)
        except:
            pass
        
        sys.exit(1)

# Python의 모듈 실행 패턴 (Node.js의 require.main === module과 유사)
if __name__ == "__main__":
    """
    이 부분은 Python의 특별한 패턴입니다
    
    Node.js 비교:
    ```javascript
    // Node.js에서
    if (require.main === module) {
        main(); // 직접 실행된 경우만 main() 호출
    }
    
    module.exports = { main }; // 다른 모듈에서 import 가능
    ```
    
    Python에서:
    ```python
    if __name__ == "__main__":
        main()  # python main.py로 직접 실행된 경우만 main() 호출
    
    # from main import main으로 다른 모듈에서 import 가능
    ```
    
    __name__ 변수:
    - 직접 실행: __name__ == "__main__"
    - import된 경우: __name__ == "main" (모듈명)
    
    이렇게 하면 다른 모듈에서 import해도 자동으로 실행되지 않습니다.
    """
    main()


# 추가 설명: Python vs Node.js 진입점 패턴
"""
🔍 진입점(Entry Point) 비교:

1. Node.js 패턴:
```javascript
// package.json
{
    "main": "index.js",
    "scripts": {
        "start": "node index.js"
    }
}

// index.js
const app = require('./app');

function main() {
    app.listen(3000);
}

if (require.main === module) {
    main();
}

module.exports = { main };
```

2. Python 패턴:
```python
# main.py
from src.app import App

def main():
    app = App()
    app.run()

if __name__ == "__main__":
    main()
```

3. 실행 방법:
   - Node.js: `npm start` 또는 `node index.js`
   - Python: `python main.py`

4. 모듈로 사용:
   - Node.js: `const { main } = require('./index')`
   - Python: `from main import main`

5. 환경 변수:
   - Node.js: `process.env.NODE_ENV`
   - Python: `os.getenv('ENVIRONMENT')`

6. 의존성 관리:
   - Node.js: `package.json` + `npm install`
   - Python: `requirements.txt` + `pip install`
"""