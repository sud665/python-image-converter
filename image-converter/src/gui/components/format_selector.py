"""
Format Selector Component
출력 포맷 선택 드롭다운 컴포넌트
"""

import tkinter as tk
from tkinter import ttk
from typing import Callable, Optional


class FormatSelector(tk.Frame):
    """
    출력 포맷 선택 드롭다운 컴포넌트
    React의 <select onChange={handleChange}>와 유사
    """
    
    def __init__(self, parent: tk.Widget, on_change: Optional[Callable] = None):
        """
        포맷 선택기 초기화
        
        Args:
            parent (tk.Widget): 부모 위젯
            on_change (Callable, optional): 선택 변경 시 콜백
        """
        super().__init__(parent, bg="#2b2b2b")
        self.on_change = on_change
        
        # 지원하는 포맷들 (React의 options 배열과 유사)
        self.formats = [
            ("JPEG (.jpg)", "JPEG"),
            ("PNG (.png)", "PNG"),
            ("BMP (.bmp)", "BMP"),
            ("TIFF (.tiff)", "TIFF"),
            ("GIF (.gif)", "GIF"),
            ("WEBP (.webp)", "WEBP"),
            ("ICO (.ico)", "ICO")
        ]
        
        self.current_format = "WEBP"  # React의 selectedFormat state와 유사
        
        self._create_widgets()
        self._setup_layout()
    
    def _create_widgets(self):
        """위젯들을 생성합니다"""
        self.label = tk.Label(
            self,
            text="출력 포맷:",
            font=("Arial", 10, "bold"),
            bg="#2b2b2b",
            fg="#e0e0e0"
        )
        
        # 콤보박스 (React의 <select>와 유사)
        self.combobox = ttk.Combobox(
            self,
            values=[display for display, _ in self.formats],
            state="readonly",  # 직접 입력 불가 (React의 select와 동일)
            width=20,
            font=("Arial", 10)
        )
        
        # ttk 스타일 설정 (다크모드)
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TCombobox', 
                       fieldbackground='#1e1e1e',
                       background='#1e1e1e',
                       foreground='#e0e0e0',
                       borderwidth=1,
                       relief='solid')
        style.map('TCombobox',
                 fieldbackground=[('readonly', '#1e1e1e')],
                 background=[('readonly', '#1e1e1e')],
                 foreground=[('readonly', '#e0e0e0')])
        
        # 기본값 설정
        self.combobox.set("WEBP (.webp)")
        
        # 이벤트 바인딩 (React의 onChange와 유사)
        self.combobox.bind("<<ComboboxSelected>>", self._on_selection_change)
        
        # 포맷 설명 라벨
        self.description_label = tk.Label(
            self,
            text=self._get_format_description("WEBP"),
            font=("Arial", 8),
            bg="#2b2b2b",
            fg="#b0b0b0",
            wraplength=300,
            justify="left"
        )
    
    def _setup_layout(self):
        """레이아웃을 설정합니다"""
        self.label.pack(anchor="w", pady=(0, 5))
        self.combobox.pack(anchor="w", pady=(0, 5))
        self.description_label.pack(anchor="w")
    
    def _on_selection_change(self, event):
        """
        선택 변경 시 호출되는 이벤트 핸들러
        React의 handleSelectionChange와 유사
        """
        selected_display = self.combobox.get()
        
        # 표시 이름으로 실제 포맷 찾기 (React의 find()와 유사)
        for display, format_code in self.formats:
            if display == selected_display:
                self.current_format = format_code
                break
        
        # 설명 업데이트
        self.description_label.config(text=self._get_format_description(self.current_format))
        
        if self.on_change:
            self.on_change(self.current_format)
    
    def _get_format_description(self, format_code: str) -> str:
        """
        포맷별 설명을 반환합니다
        React의 getFormatDescription() 유틸 함수와 유사
        
        Args:
            format_code (str): 포맷 코드
            
        Returns:
            str: 포맷 설명
        """
        descriptions = {
            "JPEG": "손실 압축. 파일 크기 작음. 웹용에 적합.",
            "PNG": "무손실 압축. 투명도 지원. 그래픽에 적합.",
            "BMP": "무압축. 파일 크기 큼. 원본 품질 유지.",
            "TIFF": "무손실 압축. 전문 인쇄용. 고품질 보존.",
            "GIF": "애니메이션 지원. 256색 제한. 웹 그래픽용.",
            "WEBP": "구글 포맷. 우수한 압축률. 최신 브라우저 지원.",
            "ICO": "아이콘 파일. 여러 크기 포함 가능."
        }
        return descriptions.get(format_code, "포맷 정보 없음")
    
    def get_selected_format(self) -> str:
        """
        선택된 포맷을 반환합니다
        React의 selectedFormat getter와 유사
        
        Returns:
            str: 선택된 포맷 코드
        """
        return self.current_format
    
    def set_format(self, format_code: str):
        """
        프로그래밍적으로 포맷을 설정합니다
        React의 setSelectedFormat()와 유사
        
        Args:
            format_code (str): 설정할 포맷 코드
        """
        for display, code in self.formats:
            if code == format_code:
                self.combobox.set(display)
                self.current_format = format_code
                self.description_label.config(text=self._get_format_description(format_code))
                break

