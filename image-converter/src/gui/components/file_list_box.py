"""
File List Box Component
파일 목록을 표시하는 컴포넌트
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Callable, Optional
from pathlib import Path


class FileListBox(tk.Frame):
    """
    파일 목록을 표시하는 컴포넌트
    React의 <FileList files={files} onSelect={handleSelect} />와 유사한 개념
    """
    
    def __init__(self, parent: tk.Widget, on_selection_change: Optional[Callable] = None):
        """
        파일 리스트박스 초기화
        
        Args:
            parent (tk.Widget): 부모 위젯 (React의 parent component와 유사)
            on_selection_change (Callable, optional): 선택 변경 시 콜백 (React의 onChange와 유사)
        
        Note:
            React: <FileListBox onSelectionChange={handleChange} />
            tkinter: FileListBox(parent, on_selection_change=handle_change)
        """
        super().__init__(parent, bg="#2b2b2b")
        self.on_selection_change = on_selection_change
        self.files = []  # React의 state와 유사
        
        self._create_widgets()
        self._setup_layout()
    
    def _create_widgets(self):
        """
        위젯들을 생성합니다
        React의 render() 메서드와 유사한 역할
        """
        # 라벨 (React의 <label>과 유사)
        self.label = tk.Label(
            self, 
            text="선택된 파일들:", 
            font=("Arial", 10, "bold"),
            bg="#2b2b2b",
            fg="#e0e0e0"
        )
        
        # 스크롤바가 있는 리스트박스 프레임
        self.listbox_frame = tk.Frame(self, bg="#2b2b2b")
        
        # 리스트박스 (React의 <select multiple>와 유사)
        self.listbox = tk.Listbox(
            self.listbox_frame,
            selectmode=tk.EXTENDED,  # 다중 선택 가능
            height=8,
            width=50,
            font=("Arial", 9),
            bg="#1e1e1e",
            fg="#e0e0e0",
            selectbackground="#0078d4",
            selectforeground="white"
        )
        
        # 세로 스크롤바 (React에서는 CSS overflow-y: scroll과 유사)
        self.v_scrollbar = ttk.Scrollbar(self.listbox_frame, orient="vertical")
        self.v_scrollbar.config(command=self.listbox.yview)
        self.listbox.config(yscrollcommand=self.v_scrollbar.set)
        
        # 가로 스크롤바
        self.h_scrollbar = ttk.Scrollbar(self.listbox_frame, orient="horizontal")
        self.h_scrollbar.config(command=self.listbox.xview)
        self.listbox.config(xscrollcommand=self.h_scrollbar.set)
        
        # 컨트롤 버튼들 (React의 <button onClick={}>와 유사)
        self.button_frame = tk.Frame(self, bg="#2b2b2b")
        
        self.clear_button = tk.Button(
            self.button_frame,
            text="목록 지우기",
            command=self.clear_files,  # React의 onClick={clearFiles}와 유사
            bg="#f44336",
            fg="black",
            font=("Arial", 9),
            cursor="hand2"
        )
        
        self.remove_selected_button = tk.Button(
            self.button_frame,
            text="선택 항목 제거",
            command=self.remove_selected_files,
            bg="#ff9800",
            fg="black",
            font=("Arial", 9),
            cursor="hand2"
        )
        
        self.info_label = tk.Label(
            self,
            text="파일이 선택되지 않았습니다",
            font=("Arial", 8),
            bg="#2b2b2b",
            fg="#b0b0b0"
        )
        
        # 이벤트 바인딩 (React의 이벤트 핸들러와 유사)
        self.listbox.bind("<<ListboxSelect>>", self._on_selection_change)
    
    def _setup_layout(self):
        """
        위젯들의 레이아웃을 설정합니다
        React의 CSS 스타일링과 유사한 역할
        """
        # 라벨 배치
        self.label.pack(pady=(0, 5), anchor="w")
        
        # 리스트박스와 스크롤바 배치
        self.listbox_frame.pack(fill="both", expand=True, pady=(0, 10))
        
        self.listbox.grid(row=0, column=0, sticky="nsew")
        self.v_scrollbar.grid(row=0, column=1, sticky="ns")
        self.h_scrollbar.grid(row=1, column=0, sticky="ew")
        
        # 그리드 설정 (React의 flex-grow와 유사)
        self.listbox_frame.grid_rowconfigure(0, weight=1)
        self.listbox_frame.grid_columnconfigure(0, weight=1)
        
        # 버튼 프레임 배치
        self.button_frame.pack(fill="x", pady=(0, 5))
        
        self.clear_button.pack(side="left", padx=(0, 5))
        self.remove_selected_button.pack(side="left")
        
        # 정보 라벨 배치
        self.info_label.pack(anchor="w")
    
    def add_files(self, file_paths: List[Path]):
        """
        파일들을 리스트에 추가합니다
        React의 setState(prevFiles => [...prevFiles, ...newFiles])와 유사
        
        Args:
            file_paths (List[Path]): 추가할 파일 경로들
        """
        for file_path in file_paths:
            if file_path not in self.files:
                self.files.append(file_path)
                # 파일명만 표시 (전체 경로는 툴팁으로)
                display_name = file_path.name
                self.listbox.insert(tk.END, display_name)
        
        self._update_info_label()
    
    def clear_files(self):
        """
        모든 파일을 제거합니다
        React의 setState([])와 유사
        """
        self.files.clear()
        self.listbox.delete(0, tk.END)
        self._update_info_label()
        
        if self.on_selection_change:
            self.on_selection_change([])
    
    def remove_selected_files(self):
        """
        선택된 파일들을 제거합니다
        React의 filter() 메서드와 유사한 개념
        """
        selected_indices = self.listbox.curselection()
        
        if not selected_indices:
            messagebox.showinfo("알림", "제거할 파일을 선택해주세요.")
            return
        
        # 역순으로 제거 (인덱스 변경 방지)
        for index in reversed(selected_indices):
            self.listbox.delete(index)
            del self.files[index]
        
        self._update_info_label()
        
        if self.on_selection_change:
            self.on_selection_change(self.get_selected_files())
    
    def get_selected_files(self) -> List[Path]:
        """
        선택된 파일들을 반환합니다
        React의 selectedItems state getter와 유사
        
        Returns:
            List[Path]: 선택된 파일 경로들
        """
        selected_indices = self.listbox.curselection()
        return [self.files[i] for i in selected_indices]
    
    def get_all_files(self) -> List[Path]:
        """
        모든 파일을 반환합니다
        React의 allItems state getter와 유사
        
        Returns:
            List[Path]: 모든 파일 경로들
        """
        return self.files.copy()
    
    def _on_selection_change(self, event):
        """
        선택 변경 시 호출되는 이벤트 핸들러
        React의 handleSelectionChange와 유사
        
        Args:
            event: tkinter 이벤트 객체
        """
        if self.on_selection_change:
            selected_files = self.get_selected_files()
            self.on_selection_change(selected_files)
    
    def _update_info_label(self):
        """
        정보 라벨을 업데이트합니다
        React의 useEffect(() => {}, [files])와 유사한 역할
        """
        file_count = len(self.files)
        if file_count == 0:
            self.info_label.config(text="파일이 선택되지 않았습니다", fg="#b0b0b0")
        else:
            self.info_label.config(text=f"총 {file_count}개 파일", fg="#e0e0e0")

