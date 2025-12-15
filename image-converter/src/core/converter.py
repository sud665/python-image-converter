"""
Image Converter Core Module
이미지 변환 핵심 로직을 담당하는 모듈
"""

import os
from typing import List, Tuple, Optional
from PIL import Image, ImageOps
import logging

# Python의 클래스는 JavaScript의 클래스와 매우 유사합니다.
# 차이점:
# - Python: self 매개변수를 명시적으로 사용 (JavaScript의 this와 유사)
# - Python: __init__() 메서드가 생성자 역할 (JavaScript의 constructor())
# - Python: private 메서드는 _로 시작 (JavaScript의 # 또는 private과 유사)
# - Python: 타입 힌팅은 선택사항 (JavaScript의 TypeScript와 유사)

class ImageConverter:
    """
    이미지 변환을 처리하는 클래스
    JavaScript의 class ImageConverter와 동일한 개념
    """
    
    def __init__(self):
        """
        클래스 초기화 메서드 (JavaScript의 constructor()와 같음)
        
        Python에서 __init__은 특별한 메서드(매직 메서드)로,
        객체가 생성될 때 자동으로 호출됩니다.
        """
        # 지원하는 입력 포맷들
        self.supported_input_formats = {
            '.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif', 
            '.gif', '.webp', '.ico', '.ppm', '.pgm', '.pbm'
        }
        
        # 지원하는 출력 포맷들
        self.supported_output_formats = {
            'JPEG', 'PNG', 'BMP', 'TIFF', 'GIF', 'WEBP', 'ICO'
        }
        
        # 로거 설정
        self.logger = logging.getLogger(__name__)
    
    def convert_image(self, input_path: str, output_format: str, quality: int = 85) -> Tuple[bool, str]:
        """
        단일 이미지를 변환합니다
        
        Args:
            input_path (str): 입력 이미지 파일 경로
            output_format (str): 출력 포맷 (예: 'JPEG', 'PNG')
            quality (int, optional): 이미지 품질 (1-100). 기본값은 85.
        
        Returns:
            Tuple[bool, str]: (성공 여부, 출력 파일 경로 또는 에러 메시지)
        
        Note:
            JavaScript의 async/await와 달리 Python에서는 동기적으로 처리됩니다.
            비동기 처리가 필요하면 asyncio 라이브러리를 사용할 수 있습니다.
        """
        try:
            # 입력 파일 존재 확인
            if not os.path.exists(input_path):
                error_msg = f"입력 파일을 찾을 수 없습니다: {input_path}"
                self.logger.error(error_msg)
                return False, error_msg
            
            # 포맷 검증
            if not self._validate_format(output_format):
                error_msg = f"지원하지 않는 출력 포맷입니다: {output_format}"
                self.logger.error(error_msg)
                return False, error_msg
            
            # 입력 파일 확장자 확인
            input_ext = os.path.splitext(input_path)[1].lower()
            if input_ext not in self.supported_input_formats:
                error_msg = f"지원하지 않는 입력 포맷입니다: {input_ext}"
                self.logger.error(error_msg)
                return False, error_msg
            
            # 출력 파일 경로 생성
            base_name = os.path.splitext(os.path.basename(input_path))[0]
            output_dir = "output"
            
            # output 디렉토리가 없으면 생성
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)
            
            # 출력 파일 확장자 결정
            format_extensions = {
                'JPEG': '.jpg',
                'PNG': '.png',
                'BMP': '.bmp',
                'TIFF': '.tiff',
                'GIF': '.gif',
                'WEBP': '.webp',
                'ICO': '.ico'
            }
            
            output_ext = format_extensions.get(output_format, '.jpg')
            output_path = os.path.join(output_dir, f"{base_name}{output_ext}")
            
            # 이미지 열기 및 변환
            with Image.open(input_path) as image:
                # EXIF 정보를 고려한 이미지 회전 보정
                image = ImageOps.exif_transpose(image)
                
                # RGBA 이미지를 JPEG로 변환할 때 RGB로 변환
                if output_format == 'JPEG' and image.mode in ('RGBA', 'LA', 'P'):
                    # 흰색 배경으로 변환
                    background = Image.new('RGB', image.size, (255, 255, 255))
                    if image.mode == 'P':
                        image = image.convert('RGBA')
                    background.paste(image, mask=image.split()[-1] if len(image.split()) > 3 else None)
                    image = background
                
                # 이미지 저장
                save_kwargs = {}
                if output_format == 'JPEG':
                    save_kwargs['quality'] = quality
                    save_kwargs['optimize'] = True
                elif output_format == 'PNG':
                    save_kwargs['optimize'] = True
                elif output_format == 'WEBP':
                    save_kwargs['quality'] = quality
                    save_kwargs['optimize'] = True
                
                image.save(output_path, format=output_format, **save_kwargs)
            
            success_msg = f"이미지가 성공적으로 변환되었습니다: {output_path}"
            self.logger.info(success_msg)
            return True, output_path
            
        except Exception as e:
            error_msg = f"이미지 변환 중 오류 발생: {str(e)}"
            self.logger.error(error_msg)
            return False, error_msg
    
    def convert_batch(self, file_list: List[str], output_format: str, quality: int = 85) -> List[Tuple[str, bool, str]]:
        """
        여러 이미지를 일괄 변환합니다
        
        Args:
            file_list (List[str]): 변환할 파일 경로 리스트
            output_format (str): 출력 포맷 (예: 'JPEG', 'PNG')
            quality (int, optional): 이미지 품질 (1-100). 기본값은 85.
        
        Returns:
            List[Tuple[str, bool, str]]: 각 파일에 대한 (파일명, 성공여부, 결과메시지) 리스트
        
        Note:
            JavaScript의 Array.map()과 유사한 개념으로,
            각 파일에 대해 convert_image()를 호출합니다.
        """
        results = []
        total_files = len(file_list)
        
        self.logger.info(f"일괄 변환 시작: {total_files}개 파일")
        
        for i, file_path in enumerate(file_list, 1):
            self.logger.info(f"변환 진행 중: {i}/{total_files} - {os.path.basename(file_path)}")
            
            success, message = self.convert_image(file_path, output_format, quality)
            results.append((os.path.basename(file_path), success, message))
        
        # 성공/실패 통계
        successful = sum(1 for _, success, _ in results if success)
        failed = total_files - successful
        
        self.logger.info(f"일괄 변환 완료: 성공 {successful}개, 실패 {failed}개")
        
        return results
    
    def _validate_format(self, format_name: str) -> bool:
        """
        출력 포맷이 지원되는지 검증합니다 (private 메서드)
        
        Args:
            format_name (str): 검증할 포맷명
        
        Returns:
            bool: 지원 여부
        
        Note:
            Python에서 _로 시작하는 메서드는 private을 의미합니다.
            (JavaScript의 #private 또는 private 키워드와 유사)
            실제로는 접근 가능하지만 관례상 외부에서 호출하지 않습니다.
        """
        return format_name.upper() in self.supported_output_formats
    
    def get_supported_formats(self) -> dict:
        """
        지원하는 포맷 정보를 반환합니다
        
        Returns:
            dict: 입력 및 출력 포맷 정보
        
        Note:
            JavaScript의 getter 메서드와 유사한 개념입니다.
        """
        return {
            'input_formats': list(self.supported_input_formats),
            'output_formats': list(self.supported_output_formats)
        }
    
    def get_image_info(self, image_path: str) -> Optional[dict]:
        """
        이미지 파일의 정보를 반환합니다
        
        Args:
            image_path (str): 이미지 파일 경로
        
        Returns:
            Optional[dict]: 이미지 정보 딕셔너리 또는 None
        """
        try:
            if not os.path.exists(image_path):
                return None
            
            with Image.open(image_path) as image:
                info = {
                    'filename': os.path.basename(image_path),
                    'size': image.size,  # (width, height)
                    'mode': image.mode,  # 'RGB', 'RGBA', etc.
                    'format': image.format,  # 'JPEG', 'PNG', etc.
                    'file_size': os.path.getsize(image_path)
                }
                
                # EXIF 정보가 있으면 추가
                if hasattr(image, '_getexif') and image._getexif():
                    info['has_exif'] = True
                else:
                    info['has_exif'] = False
                
                return info
                
        except Exception as e:
            self.logger.error(f"이미지 정보 읽기 실패: {e}")
            return None