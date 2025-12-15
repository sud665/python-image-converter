"""
Progress Display Component
진행 상황 표시 컴포넌트
"""

import tkinter as tk
from tkinter import ttk


class ProgressDisplay(tk.Frame):
    """
    진행 상황 표시 컴포넌트
    React의 <ProgressBar progress={progress} status={status} />와 유사
    """
    
    def __init__(self, parent: tk.Widget):
        """
        진행 상황 표시기 초기화
        
        Args:
            parent (tk.Widget): 부모 위젯
        """
        super().__init__(parent, bg="#2b2b2b")
        
        self.total_files = 0        # React의 totalFiles state
        self.completed_files = 0    # React의 completedFiles state
        self.current_file = ""      # React의 currentFile state
        self.is_running = False     # React의 isRunning state
        
        self._create_widgets()
        self._setup_layout()
    
    def _create_widgets(self):
        """위젯들을 생성합니다"""
        # 제목
        self.title_label = tk.Label(
            self,
            text="변환 진행 상황",
            font=("Arial", 10, "bold"),
            bg="#2b2b2b",
            fg="#e0e0e0"
        )
        
        # 프로그레스바 (React의 <progress>와 유사)
        self.progress_var = tk.DoubleVar()
        
        # ttk Progressbar 스타일 설정 (다크모드)
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('TProgressbar',
                      background='#4a9eff',
                      troughcolor='#3a3a3a',
                      borderwidth=0,
                      lightcolor='#4a9eff',
                      darkcolor='#4a9eff')
        
        self.progress_bar = ttk.Progressbar(
            self,
            variable=self.progress_var,
            maximum=100,
            length=300,
            mode='determinate',
            style='TProgressbar'
        )
        
        # 퍼센트 표시
        self.percentage_label = tk.Label(
            self,
            text="0%",
            font=("Arial", 9),
            bg="#2b2b2b",
            fg="#4a9eff"
        )
        
        # 파일 정보 표시
        self.file_info_label = tk.Label(
            self,
            text="대기 중...",
            font=("Arial", 9),
            bg="#2b2b2b",
            fg="#b0b0b0"
        )
        
        # 현재 처리 중인 파일
        self.current_file_label = tk.Label(
            self,
            text="",
            font=("Arial", 8),
            bg="#2b2b2b",
            fg="#4a9eff",
            wraplength=300
        )
        
        # 상태 메시지
        self.status_label = tk.Label(
            self,
            text="변환을 시작하려면 파일을 선택하세요",
            font=("Arial", 8),
            bg="#2b2b2b",
            fg="#b0b0b0"
        )
    
    def _setup_layout(self):
        """레이아웃을 설정합니다"""
        self.title_label.pack(pady=(0, 10))
        
        # 프로그레스바와 퍼센트를 같은 줄에
        progress_frame = tk.Frame(self, bg="#2b2b2b")
        progress_frame.pack(fill="x", pady=(0, 5))
        
        self.progress_bar.pack(in_=progress_frame, side="left", fill="x", expand=True)
        self.percentage_label.pack(in_=progress_frame, side="right", padx=(10, 0))
        
        self.file_info_label.pack(pady=(0, 5))
        self.current_file_label.pack(pady=(0, 5))
        self.status_label.pack()
    
    def start_progress(self, total_files: int):
        """
        진행 상황 추적을 시작합니다
        React의 startProgress()와 유사
        
        Args:
            total_files (int): 전체 파일 수
        """
        self.total_files = total_files
        self.completed_files = 0
        self.is_running = True
        
        self._update_display()
        self.status_label.config(text="변환 진행 중...", fg="#4a9eff")
    
    def update_progress(self, completed_files: int, current_file: str = ""):
        """
        진행 상황을 업데이트합니다
        React의 updateProgress()와 유사
        
        Args:
            completed_files (int): 완료된 파일 수
            current_file (str): 현재 처리 중인 파일명
        """
        self.completed_files = completed_files
        self.current_file = current_file
        
        self._update_display()
        
        if current_file:
            self.current_file_label.config(text=f"처리 중: {current_file}", fg="#4a9eff")
    
    def complete_progress(self, success_count: int, fail_count: int):
        """
        진행 상황을 완료 처리합니다
        React의 completeProgress()와 유사
        
        Args:
            success_count (int): 성공한 파일 수
            fail_count (int): 실패한 파일 수
        """
        self.is_running = False
        self.completed_files = self.total_files
        self.progress_var.set(100)
        self.percentage_label.config(text="100%", fg="#4a9eff")
        
        if fail_count == 0:
            self.status_label.config(text=f"✅ 모든 파일 변환 완료! ({success_count}개)", fg="#4caf50")
        else:
            self.status_label.config(
                text=f"⚠️ 변환 완료: 성공 {success_count}개, 실패 {fail_count}개", 
                fg="#ff9800"
            )
        
        self.current_file_label.config(text="", fg="#4a9eff")
    
    def reset_progress(self):
        """
        진행 상황을 초기화합니다
        React의 resetProgress()와 유사
        """
        self.total_files = 0
        self.completed_files = 0
        self.current_file = ""
        self.is_running = False
        
        self.progress_var.set(0)
        self.percentage_label.config(text="0%", fg="#4a9eff")
        self.file_info_label.config(text="대기 중...", fg="#b0b0b0")
        self.current_file_label.config(text="", fg="#4a9eff")
        self.status_label.config(text="변환을 시작하려면 파일을 선택하세요", fg="#b0b0b0")
    
    def set_error(self, message: str):
        """
        에러 상태를 설정합니다
        React의 setError()와 유사
        
        Args:
            message (str): 에러 메시지
        """
        self.is_running = False
        self.status_label.config(text=f"❌ 오류: {message}", fg="#f44336")
        self.current_file_label.config(text="", fg="#4a9eff")
    
    def _update_display(self):
        """
        화면 표시를 업데이트합니다
        React의 useEffect(() => {}, [completedFiles, totalFiles])와 유사
        """
        if self.total_files > 0:
            percentage = (self.completed_files / self.total_files) * 100
            self.progress_var.set(percentage)
            self.percentage_label.config(text=f"{percentage:.1f}%", fg="#4a9eff")
            self.file_info_label.config(text=f"{self.completed_files} / {self.total_files} 파일 완료", fg="#b0b0b0")
        else:
            self.progress_var.set(0)
            self.percentage_label.config(text="0%", fg="#4a9eff")
            self.file_info_label.config(text="대기 중...", fg="#b0b0b0")

