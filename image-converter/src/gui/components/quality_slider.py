"""
Quality Slider Component
이미지 품질 조절 슬라이더 컴포넌트
"""

import tkinter as tk
from typing import Callable, Optional


class QualitySlider(tk.Frame):
    """
    이미지 품질 조절 슬라이더 컴포넌트
    React의 <input type="range" onChange={handleChange} />와 유사
    """
    
    def __init__(self, parent: tk.Widget, initial_value: int = 100, on_change: Optional[Callable] = None):
        """
        품질 슬라이더 초기화
        
        Args:
            parent (tk.Widget): 부모 위젯
            initial_value (int): 초기 품질 값 (1-100)
            on_change (Callable, optional): 값 변경 시 콜백 (React의 onChange와 유사)
        """
        super().__init__(parent, bg="#2b2b2b")
        self.on_change = on_change
        self.current_value = initial_value
        
        self._create_widgets()
        self._setup_layout()
    
    def _create_widgets(self):
        """위젯들을 생성합니다"""
        # 라벨과 값 표시
        self.header_frame = tk.Frame(self, bg="#2b2b2b")
        
        self.label = tk.Label(
            self.header_frame, 
            text="이미지 품질:", 
            font=("Arial", 10, "bold"),
            bg="#2b2b2b",
            fg="#e0e0e0"
        )
        
        self.value_label = tk.Label(
            self.header_frame,
            text=f"{self.current_value}%",
            font=("Arial", 10),
            fg="#4a9eff",
            bg="#2b2b2b",
            width=5
        )
        
        # 슬라이더 (React의 <input type="range">와 유사)
        self.slider = tk.Scale(
            self,
            from_=1,
            to=100,
            orient="horizontal",
            length=300,
            command=self._on_value_change,  # React의 onChange와 유사
            showvalue=0,  # 값 표시 비활성화 (커스텀 라벨 사용)
            bg="#1e1e1e",
            troughcolor="#3a3a3a",
            activebackground="#4a9eff",
            fg="#e0e0e0",
            sliderrelief="flat",
            highlightthickness=0
        )
        self.slider.set(self.current_value)
        
        # 품질 설명 라벨들
        self.description_frame = tk.Frame(self, bg="#2b2b2b")
        
        self.low_label = tk.Label(
            self.description_frame,
            text="낮음 (1)",
            font=("Arial", 8),
            bg="#2b2b2b",
            fg="#b0b0b0"
        )
        
        self.high_label = tk.Label(
            self.description_frame,
            text="높음 (100)",
            font=("Arial", 8),
            bg="#2b2b2b",
            fg="#b0b0b0"
        )
        
        # 미리 정의된 품질 버튼들 (React의 preset buttons와 유사)
        self.preset_frame = tk.Frame(self, bg="#2b2b2b")
        
        presets = [
            ("최고", 95, "#4caf50"),
            ("고품질", 85, "#2196f3"),
            ("보통", 70, "#ff9800"),
            ("압축", 50, "#f44336")
        ]
        
        self.preset_buttons = []
        for name, value, color in presets:
            btn = tk.Button(
                self.preset_frame,
                text=name,
                command=lambda v=value: self.set_value(v),  # React의 onClick={() => setValue(v)}와 유사
                bg=color,
                fg="black",
                font=("Arial", 8),
                cursor="hand2",
                width=6
            )
            self.preset_buttons.append(btn)
    
    def _setup_layout(self):
        """레이아웃을 설정합니다"""
        # 헤더 (라벨과 값)
        self.header_frame.pack(fill="x", pady=(0, 5))
        self.label.pack(side="left")
        self.value_label.pack(side="right")
        
        # 슬라이더
        self.slider.pack(fill="x", pady=(0, 5))
        
        # 설명 라벨들
        self.description_frame.pack(fill="x", pady=(0, 10))
        self.low_label.pack(side="left")
        self.high_label.pack(side="right")
        
        # 미리 설정된 값 버튼들
        self.preset_frame.pack()
        for btn in self.preset_buttons:
            btn.pack(side="left", padx=2)
    
    def _on_value_change(self, value: str):
        """
        슬라이더 값 변경 시 호출
        React의 handleChange와 유사
        
        Args:
            value (str): 슬라이더에서 전달된 값 (문자열)
        """
        self.current_value = int(value)
        self.value_label.config(text=f"{self.current_value}%")
        
        if self.on_change:
            self.on_change(self.current_value)
    
    def set_value(self, value: int):
        """
        프로그래밍적으로 값을 설정합니다
        React의 setValue()와 유사
        
        Args:
            value (int): 설정할 품질 값
        """
        if 1 <= value <= 100:
            self.current_value = value
            self.slider.set(value)
            self.value_label.config(text=f"{value}%")
            
            if self.on_change:
                self.on_change(value)
    
    def get_value(self) -> int:
        """
        현재 값을 반환합니다
        React의 value state getter와 유사
        
        Returns:
            int: 현재 품질 값
        """
        return self.current_value

