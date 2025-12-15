"""
Main Window Module
메인 GUI 윈도우를 담당하는 모듈
React App.js나 Vue.js의 App.vue와 유사한 최상위 컴포넌트 역할
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
from pathlib import Path
from typing import List, Optional
import os

# 프로젝트 내부 모듈 import
from ..core.converter import ImageConverter
from ..core.file_handler import FileHandler
from ..utils.logger import get_logger
from .components import FileListBox, QualitySlider, FormatSelector, ProgressDisplay

# Python GUI 이벤트 핸들링은 JavaScript와 매우 유사합니다:
# - JavaScript: element.addEventListener('click', handleClick)
# - Python tkinter: button.config(command=handle_click)
#
# 차이점:
# - JavaScript: 이벤트 객체 자동 전달, preventDefault(), stopPropagation()
# - Python: 이벤트 객체는 선택적, 직접적인 함수 호출
# - JavaScript: 비동기 이벤트 루프, Promise/async-await
# - Python tkinter: 메인 스레드 기반, threading 모듈로 비동기 처리
# - JavaScript: DOM 이벤트 버블링
# - Python: 위젯별 독립적 이벤트 처리

class ImageConverterApp(tk.Tk):
    """
    이미지 변환기 메인 애플리케이션 윈도우
    JavaScript의 React App 컴포넌트나 Vue.js App과 유사한 역할
    """
    
    def __init__(self):
        """
        애플리케이션 초기화
        React의 App() 컴포넌트나 Vue의 created() 훅과 유사
        """
        super().__init__()
        
        # 애플리케이션 상태 (React의 useState()와 유사)
        self.selected_files: List[Path] = []    # JavaScript: const [selectedFiles, setSelectedFiles] = useState([])
        self.current_quality: int = 85          # JavaScript: const [quality, setQuality] = useState(85)
        self.current_format: str = "JPEG"       # JavaScript: const [format, setFormat] = useState("JPEG")
        self.is_converting: bool = False        # JavaScript: const [isConverting, setIsConverting] = useState(false)
        
        # 핵심 서비스 인스턴스들 (JavaScript의 service injection과 유사)
        self.converter = ImageConverter()
        self.file_handler = FileHandler()
        self.logger = get_logger(__name__)
        
        # UI 컴포넌트 참조 변수들 (React의 useRef()와 유사)
        self.file_list_box: Optional[FileListBox] = None
        self.quality_slider: Optional[QualitySlider] = None
        self.format_selector: Optional[FormatSelector] = None
        self.progress_display: Optional[ProgressDisplay] = None
        
        # UI 초기화
        self.setup_window()
        self.setup_ui()
        
        self.logger.info("🚀 Image Converter GUI 초기화 완료")
    
    def setup_window(self):
        """
        메인 윈도우 설정
        JavaScript의 document.title, window 설정과 유사
        """
        self.title("Image Converter - 이미지 변환기")
        self.geometry("800x700")
        self.minsize(600, 500)
        
        # 아이콘 설정 (선택사항)
        try:
            # self.iconbitmap("assets/icon.ico")  # Windows
            pass
        except:
            pass
        
        # 윈도우 닫기 이벤트 핸들러 (JavaScript의 window.onbeforeunload와 유사)
        self.protocol("WM_DELETE_WINDOW", self.on_window_close)
        
        # 다크모드 스타일 설정
        self.configure(bg="#1e1e1e")
    
    def setup_ui(self):
        """
        UI 레이아웃을 구성합니다
        React의 render() 메서드나 Vue의 template과 유사한 역할
        """
        # 메인 컨테이너 (JavaScript의 <div className="app-container">와 유사)
        main_container = tk.Frame(self, bg="#1e1e1e")
        main_container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # 제목 헤더 (React의 <header>와 유사)
        self.create_header(main_container)
        
        # 파일 선택 섹션 (React의 <FileSection />와 유사)
        self.create_file_section(main_container)
        
        # 설정 섹션 (React의 <SettingsSection />와 유사)
        self.create_settings_section(main_container)
        
        # 진행 상황 섹션 (React의 <ProgressSection />와 유사)
        self.create_progress_section(main_container)
        
        # 액션 버튼 섹션 (React의 <ActionSection />와 유사)
        self.create_action_section(main_container)
    
    def create_header(self, parent: tk.Widget):
        """
        헤더 섹션을 생성합니다
        React의 Header 컴포넌트와 유사
        """
        header_frame = tk.Frame(parent, bg="#1e1e1e")
        header_frame.pack(fill="x", pady=(0, 20))
        
        # 제목
        title_label = tk.Label(
            header_frame,
            text="🖼️ Image Converter",
            font=("Arial", 18, "bold"),
            bg="#1e1e1e",
            fg="#e0e0e0"
        )
        title_label.pack()
        
        # 부제목
        subtitle_label = tk.Label(
            header_frame,
            text="이미지를 다른 포맷으로 쉽게 변환하세요",
            font=("Arial", 10),
            bg="#1e1e1e",
            fg="#b0b0b0"
        )
        subtitle_label.pack()
    
    def create_file_section(self, parent: tk.Widget):
        """
        파일 선택 섹션을 생성합니다
        React의 FileSection 컴포넌트와 유사
        """
        # 섹션 프레임
        file_section = tk.LabelFrame(
            parent,
            text="📁 파일 선택",
            font=("Arial", 12, "bold"),
            bg="#2b2b2b",
            fg="#e0e0e0",
            padx=15,
            pady=10
        )
        file_section.pack(fill="both", expand=True, pady=(0, 15))
        
        # 파일 선택 버튼들 (JavaScript의 <button onClick={}>와 유사)
        button_frame = tk.Frame(file_section, bg="#2b2b2b")
        button_frame.pack(fill="x", pady=(0, 10))
        
        # 개별 파일 선택 버튼
        self.select_files_btn = tk.Button(
            button_frame,
            text="📄 파일 선택",
            command=self.on_select_files,  # JavaScript의 onClick={onSelectFiles}와 유사
            bg="#3498db",
            fg="black",
            font=("Arial", 10),
            cursor="hand2",
            padx=20
        )
        self.select_files_btn.pack(side="left", padx=(0, 10))
        
        # 폴더 선택 버튼
        self.select_folder_btn = tk.Button(
            button_frame,
            text="📂 폴더 선택",
            command=self.on_select_folder,  # JavaScript의 onClick={onSelectFolder}와 유사
            bg="#27ae60",
            fg="black",
            font=("Arial", 10),
            cursor="hand2",
            padx=20
        )
        self.select_folder_btn.pack(side="left")
        
        # 파일 리스트 컴포넌트 (React의 <FileListBox />와 유사)
        self.file_list_box = FileListBox(
            file_section,
            on_selection_change=self.on_file_selection_change  # React의 onSelectionChange prop과 유사
        )
        self.file_list_box.pack(fill="both", expand=True)
    
    def create_settings_section(self, parent: tk.Widget):
        """
        설정 섹션을 생성합니다
        React의 SettingsSection 컴포넌트와 유사
        """
        settings_section = tk.LabelFrame(
            parent,
            text="⚙️ 변환 설정",
            font=("Arial", 12, "bold"),
            bg="#2b2b2b",
            fg="#e0e0e0",
            padx=15,
            pady=10
        )
        settings_section.pack(fill="x", pady=(0, 15))
        
        # 설정을 좌우로 분할
        settings_container = tk.Frame(settings_section, bg="#2b2b2b")
        settings_container.pack(fill="x")
        
        # 왼쪽: 포맷 선택
        left_frame = tk.Frame(settings_container, bg="#2b2b2b")
        left_frame.pack(side="left", fill="x", expand=True, padx=(0, 20))
        
        self.format_selector = FormatSelector(
            left_frame,
            on_change=self.on_format_change  # React의 onChange prop과 유사
        )
        self.format_selector.pack(fill="x")
        
        # 오른쪽: 품질 설정
        right_frame = tk.Frame(settings_container, bg="#2b2b2b")
        right_frame.pack(side="right", fill="x", expand=True)
        
        self.quality_slider = QualitySlider(
            right_frame,
            initial_value=85,
            on_change=self.on_quality_change  # React의 onChange prop과 유사
        )
        self.quality_slider.pack(fill="x")
    
    def create_progress_section(self, parent: tk.Widget):
        """
        진행 상황 섹션을 생성합니다
        React의 ProgressSection 컴포넌트와 유사
        """
        progress_section = tk.LabelFrame(
            parent,
            text="📊 진행 상황",
            font=("Arial", 12, "bold"),
            bg="#2b2b2b",
            fg="#e0e0e0",
            padx=15,
            pady=10
        )
        progress_section.pack(fill="x", pady=(0, 15))
        
        self.progress_display = ProgressDisplay(progress_section)
        self.progress_display.pack(fill="x")
    
    def create_action_section(self, parent: tk.Widget):
        """
        액션 버튼 섹션을 생성합니다
        React의 ActionSection 컴포넌트와 유사
        """
        action_frame = tk.Frame(parent, bg="#1e1e1e")
        action_frame.pack(fill="x", pady=(0, 10))
        
        # 버튼들을 좌우로 균등하게 배치하기 위한 컨테이너
        button_container = tk.Frame(action_frame, bg="#1e1e1e")
        button_container.pack(fill="x", expand=True)
        
        # 변환 시작 버튼 (JavaScript의 <button onClick={startConversion}>와 유사)
        self.convert_btn = tk.Button(
            button_container,
            text="🚀 변환 시작",
            command=self.on_convert,  # JavaScript의 onClick={onConvert}와 유사
            bg="#e74c3c",
            fg="black",
            font=("Arial", 11, "bold"),
            cursor="hand2",
            padx=15,
            pady=8
        )
        self.convert_btn.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        # 출력 폴더 열기 버튼
        self.open_output_btn = tk.Button(
            button_container,
            text="📁 출력 폴더 열기",
            command=self.on_open_output_folder,
            bg="#95a5a6",
            fg="black",
            font=("Arial", 10),
            cursor="hand2",
            padx=15,
            pady=8
        )
        self.open_output_btn.pack(side="right", fill="x", expand=True, padx=(5, 0))
    
    # 이벤트 핸들러들 (JavaScript의 event handlers와 동일한 개념)
    
    def on_select_files(self):
        """
        개별 파일 선택 핸들러
        JavaScript의 const handleSelectFiles = () => {}와 유사
        
        Note:
            JavaScript: input.addEventListener('change', handleFileChange)
            Python: button.config(command=on_select_files)
        """
        try:
            # 파일 다이얼로그 열기 (JavaScript의 input type="file" multiple과 유사)
            file_paths = filedialog.askopenfilenames(
                title="이미지 파일 선택",
                filetypes=[
                    ("이미지 파일", "*.jpg *.jpeg *.png *.bmp *.tiff *.tif *.gif *.webp *.ico"),
                    ("JPEG 파일", "*.jpg *.jpeg"),
                    ("PNG 파일", "*.png"),
                    ("모든 파일", "*.*")
                ]
            )
            
            if file_paths:
                # 선택된 파일들을 Path 객체로 변환
                selected_paths = [Path(path) for path in file_paths]
                
                # 파일 리스트 컴포넌트에 추가 (React의 setFiles([...files, ...newFiles])와 유사)
                self.file_list_box.add_files(selected_paths)
                
                self.logger.info(f"📄 {len(selected_paths)}개 파일이 선택되었습니다")
                
        except Exception as e:
            self.logger.error(f"파일 선택 중 오류: {e}")
            messagebox.showerror("오류", f"파일 선택 중 오류가 발생했습니다:\n{str(e)}")
    
    def on_select_folder(self):
        """
        폴더 선택 핸들러
        JavaScript의 const handleSelectFolder = () => {}와 유사
        """
        try:
            # 폴더 다이얼로그 열기
            folder_path = filedialog.askdirectory(title="이미지가 있는 폴더 선택")
            
            if folder_path:
                # 폴더에서 이미지 파일들 찾기
                folder = Path(folder_path)
                image_files = self.file_handler.get_files_from_folder(folder)
                
                if image_files:
                    # 파일 리스트에 추가
                    self.file_list_box.add_files(image_files)
                    self.logger.info(f"📂 폴더에서 {len(image_files)}개 이미지 파일을 찾았습니다")
                else:
                    messagebox.showinfo("알림", "선택한 폴더에 이미지 파일이 없습니다.")
                    
        except Exception as e:
            self.logger.error(f"폴더 선택 중 오류: {e}")
            messagebox.showerror("오류", f"폴더 선택 중 오류가 발생했습니다:\n{str(e)}")
    
    def on_file_selection_change(self, selected_files: List[Path]):
        """
        파일 선택 변경 핸들러
        React의 const handleFileSelectionChange = (selectedFiles) => {}와 유사
        
        Args:
            selected_files (List[Path]): 선택된 파일들
            
        Note:
            JavaScript의 이벤트 콜백과 동일한 개념:
            onChange={(selectedFiles) => setSelectedFiles(selectedFiles)}
        """
        self.selected_files = selected_files
        self.logger.debug(f"선택 변경: {len(selected_files)}개 파일")
        
        # 변환 버튼 상태 업데이트 (React의 useEffect와 유사)
        self._update_convert_button_state()
    
    def on_quality_change(self, quality: int):
        """
        품질 변경 핸들러
        JavaScript의 const handleQualityChange = (quality) => {}와 유사
        
        Args:
            quality (int): 새로운 품질 값
        """
        self.current_quality = quality
        self.logger.debug(f"품질 변경: {quality}%")
    
    def on_format_change(self, format_code: str):
        """
        포맷 변경 핸들러
        JavaScript의 const handleFormatChange = (format) => {}와 유사
        
        Args:
            format_code (str): 새로운 포맷 코드
        """
        self.current_format = format_code
        self.logger.debug(f"포맷 변경: {format_code}")
    
    def on_convert(self):
        """
        변환 시작 핸들러
        JavaScript의 const handleConvert = async () => {}와 유사
        
        Note:
            Python에서는 threading을 사용하여 비동기 처리
            JavaScript에서는 async/await 사용
        """
        if self.is_converting:
            messagebox.showinfo("알림", "이미 변환이 진행 중입니다.")
            return
        
        # 파일 선택 확인
        files_to_convert = self.file_list_box.get_all_files()
        if not files_to_convert:
            messagebox.showwarning("경고", "변환할 파일을 선택해주세요.")
            return
        
        # 변환 시작 확인
        result = messagebox.askyesno(
            "변환 확인",
            f"{len(files_to_convert)}개 파일을 {self.current_format} 포맷으로 변환하시겠습니까?\n"
            f"품질: {self.current_quality}%"
        )
        
        if result:
            # 비동기 변환 시작 (JavaScript의 async 함수와 유사)
            self._start_conversion_thread(files_to_convert)
    
    def on_open_output_folder(self):
        """
        출력 폴더 열기 핸들러
        JavaScript의 const handleOpenOutputFolder = () => {}와 유사
        """
        try:
            output_dir = Path("output")
            if output_dir.exists():
                # OS별 폴더 열기 (JavaScript의 window.open()과 유사한 개념)
                import subprocess
                import sys
                
                if sys.platform == "win32":
                    os.startfile(output_dir)
                elif sys.platform == "darwin":  # macOS
                    subprocess.run(["open", output_dir])
                else:  # Linux
                    subprocess.run(["xdg-open", output_dir])
            else:
                messagebox.showinfo("알림", "아직 출력 폴더가 생성되지 않았습니다.")
                
        except Exception as e:
            self.logger.error(f"폴더 열기 실패: {e}")
            messagebox.showerror("오류", f"폴더를 열 수 없습니다:\n{str(e)}")
    
    def on_window_close(self):
        """
        윈도우 닫기 핸들러
        JavaScript의 window.onbeforeunload와 유사
        """
        if self.is_converting:
            result = messagebox.askyesnocancel(
                "종료 확인",
                "변환이 진행 중입니다. 정말 종료하시겠습니까?"
            )
            if not result:
                return
        
        self.logger.info("🔴 Image Converter 애플리케이션 종료")
        self.destroy()
    
    # 비동기 처리 메서드들 (JavaScript의 async/await와 유사한 개념)
    
    def _start_conversion_thread(self, files: List[Path]):
        """
        별도 스레드에서 변환을 시작합니다
        JavaScript의 Web Workers나 async 함수와 유사한 개념
        
        Args:
            files (List[Path]): 변환할 파일들
        """
        self.is_converting = True
        self._update_ui_for_conversion_start(len(files))
        
        # 백그라운드 스레드에서 변환 실행 (JavaScript의 setTimeout이나 Worker와 유사)
        conversion_thread = threading.Thread(
            target=self._conversion_worker,
            args=(files,),
            daemon=True
        )
        conversion_thread.start()
    
    def _conversion_worker(self, files: List[Path]):
        """
        실제 변환 작업을 수행하는 워커 함수
        JavaScript의 Web Worker function과 유사
        
        Args:
            files (List[Path]): 변환할 파일들
        """
        try:
            self.logger.info(f"🔄 변환 시작: {len(files)}개 파일")
            
            # 변환 결과 수집
            results = self.converter.convert_batch(
                [str(file) for file in files],
                self.current_format,
                self.current_quality
            )
            
            # 결과 처리 (JavaScript의 Promise.then()과 유사)
            success_count = sum(1 for _, success, _ in results if success)
            fail_count = len(results) - success_count
            
            # UI 업데이트는 메인 스레드에서 실행 (JavaScript의 postMessage()와 유사)
            self.after(0, lambda: self._on_conversion_complete(success_count, fail_count, results))
            
        except Exception as e:
            self.logger.error(f"변환 중 오류: {e}")
            # 에러도 메인 스레드에서 처리
            self.after(0, lambda: self._on_conversion_error(str(e)))
    
    def _update_ui_for_conversion_start(self, total_files: int):
        """
        변환 시작 시 UI 업데이트
        React의 setState 또는 Vue의 reactive data 업데이트와 유사
        
        Args:
            total_files (int): 전체 파일 수
        """
        self.convert_btn.config(text="🔄 변환 중...", state="disabled")
        self.progress_display.start_progress(total_files)
    
    def _on_conversion_complete(self, success_count: int, fail_count: int, results):
        """
        변환 완료 시 호출되는 메서드
        JavaScript의 Promise.then() 또는 async 함수의 완료 처리와 유사
        
        Args:
            success_count (int): 성공한 파일 수
            fail_count (int): 실패한 파일 수
            results: 변환 결과 목록
        """
        self.is_converting = False
        
        # UI 상태 복구 (React의 setState와 유사)
        self.convert_btn.config(text="🚀 변환 시작", state="normal")
        self.progress_display.complete_progress(success_count, fail_count)
        
        # 결과 메시지 표시
        if fail_count == 0:
            self.show_result(f"✅ 모든 파일이 성공적으로 변환되었습니다!\n성공: {success_count}개")
        else:
            self.show_result(f"⚠️ 변환 완료\n성공: {success_count}개\n실패: {fail_count}개")
        
        self.logger.info(f"✅ 변환 완료: 성공 {success_count}개, 실패 {fail_count}개")
    
    def _on_conversion_error(self, error_message: str):
        """
        변환 오류 시 호출되는 메서드
        JavaScript의 Promise.catch() 또는 try-catch와 유사
        
        Args:
            error_message (str): 오류 메시지
        """
        self.is_converting = False
        
        # UI 상태 복구
        self.convert_btn.config(text="🚀 변환 시작", state="normal")
        self.progress_display.set_error(error_message)
        
        # 오류 메시지 표시
        messagebox.showerror("변환 오류", f"변환 중 오류가 발생했습니다:\n{error_message}")
    
    def update_progress(self, current: int, total: int, current_file: str = ""):
        """
        진행률 업데이트 (외부에서 호출 가능)
        JavaScript의 progress callback과 유사
        
        Args:
            current (int): 현재 진행된 파일 수
            total (int): 전체 파일 수
            current_file (str): 현재 처리 중인 파일명
        """
        if self.progress_display:
            self.progress_display.update_progress(current, current_file)
    
    def show_result(self, message: str):
        """
        결과 메시지를 표시합니다
        JavaScript의 alert() 또는 toast notification과 유사
        
        Args:
            message (str): 표시할 메시지
        """
        messagebox.showinfo("변환 완료", message)
    
    def _update_convert_button_state(self):
        """
        변환 버튼 상태를 업데이트합니다
        React의 useEffect(() => {}, [dependencies])와 유사한 역할
        """
        has_files = len(self.file_list_box.get_all_files()) > 0 if self.file_list_box else False
        
        if has_files and not self.is_converting:
            self.convert_btn.config(state="normal")
        else:
            self.convert_btn.config(state="disabled")
    
    def run(self):
        """
        애플리케이션을 실행합니다
        JavaScript의 ReactDOM.render()나 Vue app.mount()와 유사
        """
        try:
            self.logger.info("🎯 GUI 애플리케이션 시작")
            self.mainloop()  # tkinter 이벤트 루프 시작 (JavaScript의 event loop와 유사)
        except KeyboardInterrupt:
            self.logger.info("사용자에 의한 종료")
        except Exception as e:
            self.logger.error(f"애플리케이션 실행 중 오류: {e}")
            messagebox.showerror("시스템 오류", f"애플리케이션 오류:\n{str(e)}")


# 사용 예시 (JavaScript와 비교)
"""
JavaScript (React):
```javascript
function App() {
    const [files, setFiles] = useState([]);
    const [quality, setQuality] = useState(85);
    const [format, setFormat] = useState('JPEG');
    const [isConverting, setIsConverting] = useState(false);
    
    const handleFileSelect = (newFiles) => {
        setFiles([...files, ...newFiles]);
    };
    
    const handleConvert = async () => {
        setIsConverting(true);
        try {
            const result = await convertImages(files, format, quality);
            showResult(result);
        } catch (error) {
            showError(error);
        } finally {
            setIsConverting(false);
        }
    };
    
    return (
        <div className="app">
            <FileSelector onSelect={handleFileSelect} />
            <QualitySlider value={quality} onChange={setQuality} />
            <FormatSelector value={format} onChange={setFormat} />
            <button onClick={handleConvert} disabled={isConverting}>
                {isConverting ? '변환 중...' : '변환 시작'}
            </button>
        </div>
    );
}

ReactDOM.render(<App />, document.getElementById('root'));
```

Python (tkinter):
```python
class ImageConverterApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.files = []
        self.quality = 85
        self.format = 'JPEG'
        self.is_converting = False
        
        self.setup_ui()
    
    def on_select_files(self):
        new_files = filedialog.askopenfilenames()
        self.files.extend(new_files)
        self.file_list_box.add_files(new_files)
    
    def on_convert(self):
        self.is_converting = True
        self.convert_btn.config(text="변환 중...", state="disabled")
        
        # 백그라운드에서 변환 실행
        thread = threading.Thread(target=self._conversion_worker)
        thread.start()
    
    def run(self):
        self.mainloop()

if __name__ == "__main__":
    app = ImageConverterApp()
    app.run()
```

주요 차이점:
1. 상태 관리: React hooks vs Python 인스턴스 변수
2. 이벤트 처리: JavaScript 이벤트 리스너 vs Python 콜백 함수
3. 비동기 처리: JavaScript async/await vs Python threading
4. UI 업데이트: React state 변경 vs tkinter 직접 조작
5. 라이프사이클: React useEffect vs Python 메서드 직접 호출
"""