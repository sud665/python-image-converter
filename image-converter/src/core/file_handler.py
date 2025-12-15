"""
File Handler Module
파일 처리 관련 유틸리티를 담당하는 모듈
"""

import os
from pathlib import Path
from typing import List, Dict, Optional, Union
from PIL import Image
import logging

# Python의 pathlib.Path는 Node.js의 path 모듈과 유사합니다.
# 차이점:
# - Python: Path() 객체로 경로 조작 (path.join(), path.resolve()와 유사)
# - Python: / 연산자로 경로 결합 가능 (Path('folder') / 'file.txt')
# - Python: .exists(), .is_file(), .is_dir() 등 메서드 제공
# - Node.js: path.join(), path.resolve(), fs.existsSync() 등 함수 사용

class FileHandler:
    """
    파일 처리를 담당하는 클래스
    JavaScript의 FileSystem API나 Node.js의 fs 모듈과 유사한 역할
    """
    
    def __init__(self):
        """
        FileHandler 초기화
        JavaScript의 constructor()와 동일한 개념
        """
        # 지원하는 이미지 파일 확장자들
        # JavaScript의 Set이나 Array와 유사하지만 Python에서는 set 자료형 사용
        self.supported_extensions = {
            '.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif',
            '.gif', '.webp', '.ico', '.ppm', '.pgm', '.pbm'
        }
        
        # 로거 설정
        self.logger = logging.getLogger(__name__)
    
    def get_files_from_folder(self, folder_path: Union[str, Path]) -> List[Path]:
        """
        폴더에서 이미지 파일만 찾아서 반환합니다
        
        Args:
            folder_path (Union[str, Path]): 검색할 폴더 경로
        
        Returns:
            List[Path]: 이미지 파일 경로 리스트
        
        Note:
            JavaScript의 fs.readdir()이나 glob 패턴과 유사한 기능
            Python의 pathlib은 더 객체지향적인 방식으로 경로를 다룹니다
        """
        try:
            # str을 Path 객체로 변환 (JavaScript의 new URL()과 유사)
            folder = Path(folder_path)
            
            # 폴더가 존재하지 않으면 빈 리스트 반환
            if not folder.exists():
                self.logger.warning(f"폴더가 존재하지 않습니다: {folder}")
                return []
            
            if not folder.is_dir():
                self.logger.warning(f"지정된 경로가 폴더가 아닙니다: {folder}")
                return []
            
            image_files = []
            
            # 폴더 내 모든 파일 검사
            # JavaScript의 fs.readdir() + filter()와 유사
            for file_path in folder.iterdir():
                if file_path.is_file():
                    # 파일 확장자 확인 (대소문자 구분 없음)
                    if file_path.suffix.lower() in self.supported_extensions:
                        image_files.append(file_path)
            
            # 파일명으로 정렬 (JavaScript의 Array.sort()와 유사)
            image_files.sort(key=lambda x: x.name.lower())
            
            self.logger.info(f"폴더 '{folder}'에서 {len(image_files)}개의 이미지 파일을 찾았습니다")
            return image_files
            
        except Exception as e:
            self.logger.error(f"폴더 검색 중 오류 발생: {e}")
            return []
    
    def validate_file(self, file_path: Union[str, Path]) -> Dict[str, Union[bool, str]]:
        """
        파일이 유효한 이미지인지 확인합니다
        
        Args:
            file_path (Union[str, Path]): 검증할 파일 경로
        
        Returns:
            Dict[str, Union[bool, str]]: 검증 결과
                - is_valid (bool): 유효 여부
                - message (str): 결과 메시지
                - error (str, optional): 오류 메시지 (실패 시)
        
        Note:
            JavaScript의 Promise<{isValid: boolean, message: string}>와 유사한 구조
        """
        try:
            file_path = Path(file_path)
            
            # 파일 존재 여부 확인 (JavaScript의 fs.existsSync()와 유사)
            if not file_path.exists():
                return {
                    'is_valid': False,
                    'message': '파일이 존재하지 않습니다',
                    'error': 'FILE_NOT_FOUND'
                }
            
            # 파일인지 확인 (폴더가 아닌지)
            if not file_path.is_file():
                return {
                    'is_valid': False,
                    'message': '지정된 경로가 파일이 아닙니다',
                    'error': 'NOT_A_FILE'
                }
            
            # 확장자 확인
            if file_path.suffix.lower() not in self.supported_extensions:
                return {
                    'is_valid': False,
                    'message': f'지원하지 않는 파일 형식입니다: {file_path.suffix}',
                    'error': 'UNSUPPORTED_FORMAT'
                }
            
            # 실제 이미지 파일인지 PIL로 확인
            # JavaScript의 FileReader API와 유사한 개념
            try:
                with Image.open(file_path) as img:
                    # 이미지 정보를 읽어서 유효성 확인
                    img.verify()  # 이미지 파일 무결성 검사
                
                return {
                    'is_valid': True,
                    'message': '유효한 이미지 파일입니다'
                }
                
            except Exception as img_error:
                return {
                    'is_valid': False,
                    'message': '손상되었거나 유효하지 않은 이미지 파일입니다',
                    'error': f'IMAGE_VALIDATION_ERROR: {str(img_error)}'
                }
            
        except Exception as e:
            return {
                'is_valid': False,
                'message': f'파일 검증 중 오류가 발생했습니다: {str(e)}',
                'error': f'VALIDATION_ERROR: {str(e)}'
            }
    
    def get_file_info(self, file_path: Union[str, Path]) -> Optional[Dict[str, Union[str, int, tuple]]]:
        """
        파일 정보를 반환합니다 (크기, 포맷 등)
        
        Args:
            file_path (Union[str, Path]): 정보를 가져올 파일 경로
        
        Returns:
            Optional[Dict]: 파일 정보 딕셔너리 또는 None
                - name (str): 파일명
                - size_bytes (int): 파일 크기 (바이트)
                - size_mb (float): 파일 크기 (MB)
                - extension (str): 파일 확장자
                - format (str): 이미지 포맷
                - dimensions (tuple): 이미지 크기 (width, height)
                - mode (str): 색상 모드 (RGB, RGBA 등)
                - created_time (str): 생성 시간
                - modified_time (str): 수정 시간
        
        Note:
            JavaScript의 File API의 size, name, lastModified 등과 유사
            하지만 이미지 메타데이터까지 포함하는 더 상세한 정보 제공
        """
        try:
            file_path = Path(file_path)
            
            # 파일 유효성 검사
            validation_result = self.validate_file(file_path)
            if not validation_result['is_valid']:
                self.logger.warning(f"파일 정보 가져오기 실패: {validation_result['message']}")
                return None
            
            # 파일 시스템 정보 (JavaScript의 fs.stat()와 유사)
            stat_info = file_path.stat()
            file_size_bytes = stat_info.st_size
            file_size_mb = round(file_size_bytes / (1024 * 1024), 2)
            
            # 시간 정보 (JavaScript의 Date와 유사)
            import datetime
            created_time = datetime.datetime.fromtimestamp(stat_info.st_ctime).strftime('%Y-%m-%d %H:%M:%S')
            modified_time = datetime.datetime.fromtimestamp(stat_info.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
            
            # 이미지 메타데이터
            with Image.open(file_path) as img:
                file_info = {
                    'name': file_path.name,
                    'size_bytes': file_size_bytes,
                    'size_mb': file_size_mb,
                    'extension': file_path.suffix.lower(),
                    'format': img.format or 'UNKNOWN',
                    'dimensions': img.size,  # (width, height)
                    'mode': img.mode,  # 'RGB', 'RGBA', 'L' 등
                    'created_time': created_time,
                    'modified_time': modified_time
                }
                
                # 추가 이미지 정보
                if hasattr(img, 'info'):
                    file_info['dpi'] = img.info.get('dpi', (72, 72))
                    file_info['has_transparency'] = 'transparency' in img.info or img.mode in ('RGBA', 'LA')
                
                return file_info
                
        except Exception as e:
            self.logger.error(f"파일 정보 가져오기 실패: {e}")
            return None
    
    def get_folder_stats(self, folder_path: Union[str, Path]) -> Dict[str, Union[int, List[str]]]:
        """
        폴더의 이미지 파일 통계를 반환합니다
        
        Args:
            folder_path (Union[str, Path]): 분석할 폴더 경로
        
        Returns:
            Dict: 폴더 통계 정보
                - total_files (int): 전체 이미지 파일 수
                - total_size_mb (float): 전체 크기 (MB)
                - formats (List[str]): 발견된 이미지 포맷 리스트
                - largest_file (Dict): 가장 큰 파일 정보
                - smallest_file (Dict): 가장 작은 파일 정보
        
        Note:
            JavaScript의 Array.reduce()나 Map을 사용한 데이터 집계와 유사
        """
        try:
            image_files = self.get_files_from_folder(folder_path)
            
            if not image_files:
                return {
                    'total_files': 0,
                    'total_size_mb': 0.0,
                    'formats': [],
                    'largest_file': None,
                    'smallest_file': None
                }
            
            total_size = 0
            formats = set()
            file_sizes = []
            
            # 각 파일 정보 수집 (JavaScript의 forEach()와 유사)
            for file_path in image_files:
                file_info = self.get_file_info(file_path)
                if file_info:
                    total_size += file_info['size_bytes']
                    formats.add(file_info['format'])
                    file_sizes.append({
                        'path': file_path,
                        'size': file_info['size_bytes'],
                        'name': file_info['name']
                    })
            
            # 최대/최소 파일 찾기 (JavaScript의 Math.max/min과 유사)
            largest_file = max(file_sizes, key=lambda x: x['size']) if file_sizes else None
            smallest_file = min(file_sizes, key=lambda x: x['size']) if file_sizes else None
            
            return {
                'total_files': len(image_files),
                'total_size_mb': round(total_size / (1024 * 1024), 2),
                'formats': sorted(list(formats)),
                'largest_file': largest_file,
                'smallest_file': smallest_file
            }
            
        except Exception as e:
            self.logger.error(f"폴더 통계 생성 실패: {e}")
            return {
                'total_files': 0,
                'total_size_mb': 0.0,
                'formats': [],
                'largest_file': None,
                'smallest_file': None
            }
    
    def create_output_directory(self, base_path: Union[str, Path] = "output") -> Path:
        """
        출력 디렉토리를 생성합니다
        
        Args:
            base_path (Union[str, Path]): 기본 출력 경로
        
        Returns:
            Path: 생성된 디렉토리 경로
        
        Note:
            JavaScript의 fs.mkdirSync({recursive: true})와 유사
        """
        try:
            output_dir = Path(base_path)
            output_dir.mkdir(parents=True, exist_ok=True)  # 부모 디렉토리도 함께 생성
            self.logger.info(f"출력 디렉토리 준비: {output_dir}")
            return output_dir
            
        except Exception as e:
            self.logger.error(f"출력 디렉토리 생성 실패: {e}")
            # 기본값으로 현재 디렉토리 반환
            return Path(".")