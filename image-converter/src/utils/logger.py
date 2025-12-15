"""
Logger Utility Module
Python의 강력한 로깅 시스템을 설정하는 모듈
JavaScript의 console.log보다 훨씬 더 체계적이고 강력한 기능 제공
"""

import os
import logging
from pathlib import Path
from typing import Optional
from datetime import datetime

# Python의 logging 모듈은 JavaScript의 console API보다 훨씬 강력합니다.
# 차이점:
# - JavaScript: console.log(), console.warn(), console.error() 등 단순한 출력
# - Python: 레벨별 로그, 포맷터, 핸들러, 필터 등 복합적인 로깅 시스템
# - JavaScript: 대부분 브라우저 콘솔이나 Node.js 콘솔에만 출력
# - Python: 파일, 네트워크, 데이터베이스 등 다양한 출력 대상 지원

class LoggerSetup:
    """
    애플리케이션 전체에서 사용할 로거 설정 클래스
    JavaScript의 winston, bunyan 같은 로깅 라이브러리와 유사한 역할
    """
    
    def __init__(self, name: str = "image_converter", log_dir: str = "logs"):
        """
        로거 초기화
        
        Args:
            name (str): 로거 이름 (JavaScript의 logger category와 유사)
            log_dir (str): 로그 파일을 저장할 디렉토리
        """
        self.logger_name = name
        self.log_dir = Path(log_dir)
        self.logger = None
        
        # 로그 디렉토리 생성
        self.log_dir.mkdir(exist_ok=True)
    
    def setup_logger(self, 
                    level: int = logging.INFO,
                    console_output: bool = True,
                    file_output: bool = True,
                    max_file_size: int = 10 * 1024 * 1024) -> logging.Logger:  # 10MB
        """
        로거를 설정합니다
        
        Args:
            level (int): 로그 레벨 (DEBUG=10, INFO=20, WARNING=30, ERROR=40, CRITICAL=50)
            console_output (bool): 콘솔 출력 여부
            file_output (bool): 파일 출력 여부
            max_file_size (int): 로그 파일 최대 크기 (바이트)
        
        Returns:
            logging.Logger: 설정된 로거 객체
        
        Note:
            JavaScript의 winston 설정과 유사:
            const logger = winston.createLogger({
                level: 'info',
                transports: [
                    new winston.transports.Console(),
                    new winston.transports.File({filename: 'app.log'})
                ]
            });
        """
        # 로거 생성 또는 기존 로거 가져오기
        self.logger = logging.getLogger(self.logger_name)
        self.logger.setLevel(level)
        
        # 기존 핸들러 제거 (중복 방지)
        for handler in self.logger.handlers[:]:
            self.logger.removeHandler(handler)
        
        # 콘솔 핸들러 설정 (JavaScript의 console.log와 유사)
        if console_output:
            console_handler = logging.StreamHandler()
            console_handler.setLevel(level)
            console_formatter = self._get_console_formatter()
            console_handler.setFormatter(console_formatter)
            self.logger.addHandler(console_handler)
        
        # 파일 핸들러 설정 (JavaScript에서는 별도 라이브러리 필요)
        if file_output:
            from logging.handlers import RotatingFileHandler
            
            # 로그 파일 경로
            log_file = self.log_dir / "app.log"
            
            # 회전하는 파일 핸들러 (파일 크기 제한)
            file_handler = RotatingFileHandler(
                log_file,
                maxBytes=max_file_size,
                backupCount=5,  # 최대 5개의 백업 파일
                encoding='utf-8'
            )
            file_handler.setLevel(level)
            file_formatter = self._get_file_formatter()
            file_handler.setFormatter(file_formatter)
            self.logger.addHandler(file_handler)
        
        # 상위 로거로 전파 방지
        self.logger.propagate = False
        
        return self.logger
    
    def _get_console_formatter(self) -> logging.Formatter:
        """
        콘솔 출력용 포맷터 생성
        
        Returns:
            logging.Formatter: 콘솔용 포맷터
        
        Note:
            JavaScript의 chalk나 colors 라이브러리로 색상을 입히는 것과 유사
        """
        # ANSI 컬러 코드 (JavaScript의 chalk와 유사)
        class ColoredFormatter(logging.Formatter):
            """컬러 출력을 위한 커스텀 포맷터"""
            
            # 색상 정의 (JavaScript의 chalk.red, chalk.blue와 유사)
            COLORS = {
                'DEBUG': '\033[36m',    # 청록색 (cyan)
                'INFO': '\033[32m',     # 녹색 (green)
                'WARNING': '\033[33m',  # 노란색 (yellow)
                'ERROR': '\033[31m',    # 빨간색 (red)
                'CRITICAL': '\033[35m', # 자주색 (magenta)
                'RESET': '\033[0m'      # 색상 리셋
            }
            
            def format(self, record):
                # 로그 레벨에 따른 색상 적용
                color = self.COLORS.get(record.levelname, self.COLORS['RESET'])
                record.levelname = f"{color}{record.levelname:<8}{self.COLORS['RESET']}"
                return super().format(record)
        
        # 콘솔용 포맷 (간결한 형태)
        console_format = "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        console_formatter = ColoredFormatter(
            console_format,
            datefmt="%H:%M:%S"  # 시간만 표시 (JavaScript의 new Date().toTimeString()과 유사)
        )
        
        return console_formatter
    
    def _get_file_formatter(self) -> logging.Formatter:
        """
        파일 출력용 포맷터 생성
        
        Returns:
            logging.Formatter: 파일용 포맷터
        """
        # 파일용 포맷 (상세한 정보 포함)
        file_format = (
            "%(asctime)s | %(levelname)-8s | %(name)s | "
            "%(filename)s:%(lineno)d | %(funcName)s() | %(message)s"
        )
        file_formatter = logging.Formatter(
            file_format,
            datefmt="%Y-%m-%d %H:%M:%S"  # 전체 날짜와 시간 (JavaScript의 new Date().toISOString()과 유사)
        )
        
        return file_formatter
    
    def get_logger(self) -> Optional[logging.Logger]:
        """
        설정된 로거를 반환합니다
        
        Returns:
            Optional[logging.Logger]: 로거 객체 또는 None
        """
        return self.logger


# 전역 로거 설정 함수들 (JavaScript의 export function과 유사)

def setup_application_logger(level: int = logging.INFO, 
                           console: bool = True, 
                           file_logging: bool = True) -> logging.Logger:
    """
    애플리케이션 전체에서 사용할 로거를 설정합니다
    
    Args:
        level (int): 로그 레벨
        console (bool): 콘솔 출력 여부
        file_logging (bool): 파일 로깅 여부
    
    Returns:
        logging.Logger: 설정된 로거
    
    사용 예시:
        # JavaScript에서:
        // import { createLogger } from 'winston';
        // const logger = createLogger({...});
        
        # Python에서:
        from src.utils.logger import setup_application_logger
        logger = setup_application_logger()
        
        logger.info("애플리케이션 시작")
        logger.warning("주의: 메모리 사용량이 높습니다")
        logger.error("파일을 찾을 수 없습니다")
    """
    logger_setup = LoggerSetup()
    return logger_setup.setup_logger(level, console, file_logging)


def get_logger(name: str) -> logging.Logger:
    """
    특정 모듈용 로거를 가져옵니다
    
    Args:
        name (str): 로거 이름 (보통 __name__ 사용)
    
    Returns:
        logging.Logger: 로거 객체
    
    사용 예시:
        # JavaScript에서:
        // const logger = require('./logger').getLogger('moduleName');
        
        # Python에서:
        from src.utils.logger import get_logger
        logger = get_logger(__name__)
        
        logger.debug("디버그 정보")
        logger.info("정보 메시지")
    """
    return logging.getLogger(name)


# 사용 예시들을 보여주는 함수
def demonstration_examples():
    """
    로깅 사용 예시들
    
    Note:
        이 함수는 실제 사용하지 말고 참고용으로만 사용하세요.
    """
    
    # 1. 기본 로거 설정
    logger = setup_application_logger()
    
    # 2. 다양한 로그 레벨 사용 (JavaScript의 console.log/warn/error보다 세분화)
    logger.debug("디버그 메시지 - 개발 중에만 표시")           # JavaScript: console.debug()
    logger.info("정보 메시지 - 일반적인 상황")                # JavaScript: console.log()
    logger.warning("경고 메시지 - 주의가 필요한 상황")         # JavaScript: console.warn()
    logger.error("오류 메시지 - 문제가 발생했지만 계속 실행")    # JavaScript: console.error()
    logger.critical("치명적 오류 - 프로그램 중단 필요")        # JavaScript: console.error() + process.exit()
    
    # 3. 변수 포함한 로깅 (JavaScript의 템플릿 리터럴과 유사)
    user_name = "홍길동"
    file_count = 5
    
    # JavaScript: console.log(`사용자 ${userName}이 ${fileCount}개 파일을 업로드했습니다`);
    # Python: f-string 사용
    logger.info(f"사용자 {user_name}이 {file_count}개 파일을 업로드했습니다")
    
    # 또는 %s 포맷 사용
    logger.info("사용자 %s이 %d개 파일을 업로드했습니다", user_name, file_count)
    
    # 4. 예외 로깅 (JavaScript의 try-catch보다 상세한 정보)
    try:
        result = 10 / 0
    except ZeroDivisionError as e:
        # JavaScript: console.error('Error:', e.message);
        # Python: 전체 스택 트레이스 포함
        logger.exception("나누기 오류 발생: %s", str(e))
        
        # 또는 명시적으로
        logger.error("나누기 오류 발생: %s", str(e), exc_info=True)
    
    # 5. 구조화된 데이터 로깅
    user_data = {
        "name": "홍길동",
        "age": 30,
        "files": ["image1.jpg", "image2.png"]
    }
    
    # JavaScript: console.log('User data:', JSON.stringify(userData));
    # Python: 딕셔너리를 직접 로깅
    logger.info("사용자 데이터: %s", user_data)
    
    # 6. 조건부 로깅 (성능 최적화)
    if logger.isEnabledFor(logging.DEBUG):
        # 복잡한 연산이 필요한 로그는 조건부로 실행
        expensive_data = calculate_expensive_stats()
        logger.debug("상세 통계: %s", expensive_data)


def calculate_expensive_stats():
    """예시용 함수 - 실제로는 복잡한 연산"""
    return {"processing_time": "1.5s", "memory_usage": "150MB"}


# 특수한 로거들 (JavaScript의 다양한 logging 라이브러리와 유사)

class PerformanceLogger:
    """
    성능 측정용 로거 (JavaScript의 console.time()과 유사)
    """
    
    def __init__(self, logger: logging.Logger):
        self.logger = logger
        self.start_times = {}
    
    def start_timer(self, name: str):
        """타이머 시작 (JavaScript의 console.time()과 유사)"""
        import time
        self.start_times[name] = time.time()
        self.logger.debug(f"⏱️  타이머 시작: {name}")
    
    def end_timer(self, name: str):
        """타이머 종료 및 결과 출력 (JavaScript의 console.timeEnd()와 유사)"""
        import time
        if name in self.start_times:
            elapsed = time.time() - self.start_times[name]
            self.logger.info(f"⏱️  {name}: {elapsed:.3f}초 소요")
            del self.start_times[name]
        else:
            self.logger.warning(f"타이머 '{name}'을 찾을 수 없습니다")


# 사용 예시 (실제 애플리케이션에서 사용할 패턴)
"""
# 1. 모듈에서 로거 사용하기

# converter.py에서:
from src.utils.logger import get_logger

class ImageConverter:
    def __init__(self):
        self.logger = get_logger(__name__)  # 'src.core.converter' 같은 이름이 자동으로 설정됨
    
    def convert_image(self, path):
        self.logger.info(f"이미지 변환 시작: {path}")
        try:
            # 변환 로직
            self.logger.info("변환 완료")
        except Exception as e:
            self.logger.error(f"변환 실패: {e}")

# 2. main.py에서 로거 초기화

# main.py에서:
from src.utils.logger import setup_application_logger

def main():
    # 애플리케이션 시작 시 로거 설정
    logger = setup_application_logger(level=logging.INFO)
    logger.info("🚀 Image Converter 애플리케이션 시작")
    
    try:
        app = ImageConverterApp()
        app.run()
    except Exception as e:
        logger.critical("애플리케이션 치명적 오류: %s", e, exc_info=True)
        sys.exit(1)

# 3. 성능 측정

from src.utils.logger import get_logger, PerformanceLogger

logger = get_logger(__name__)
perf_logger = PerformanceLogger(logger)

def batch_convert():
    perf_logger.start_timer("batch_conversion")
    # 변환 작업 수행
    perf_logger.end_timer("batch_conversion")
"""