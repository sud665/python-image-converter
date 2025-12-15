# Image Converter

Python GUI 이미지 변환기입니다. 다양한 형식의 이미지를 다른 형식으로 쉽게 변환할 수 있습니다.

## 기능

- 다양한 이미지 형식 지원 (PNG, JPG, JPEG, BMP, TIFF 등)
- 사용자 친화적인 GUI 인터페이스
- 배치 변환 기능
- 이미지 품질 설정

## 프로젝트 구조

```
image-converter/
├── src/
│   ├── gui/          # GUI 컴포넌트
│   ├── core/         # 핵심 변환 로직
│   └── utils/        # 유틸리티 함수
├── tests/            # 테스트 코드
├── assets/           # 리소스 파일
├── output/           # 변환된 파일 출력
├── main.py           # 애플리케이션 진입점
└── requirements.txt  # 의존성 패키지
```

## 설치 및 실행

1. 프로젝트 클론 또는 다운로드
2. 가상환경 생성 및 활성화:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

3. 의존성 설치:
   ```bash
   pip install -r requirements.txt
   ```

4. 애플리케이션 실행:
   ```bash
   python main.py
   ```

## 요구사항

- Python 3.7+
- Pillow 10.0.0+

## 사용법

1. 프로그램을 실행합니다
2. 변환할 이미지 파일을 선택합니다
3. 출력 형식을 선택합니다
4. 변환 버튼을 클릭합니다
5. 변환된 파일은 output 폴더에 저장됩니다