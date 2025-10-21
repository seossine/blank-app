# 📄 OCR 이미지 텍스트 추출 앱

Streamlit 기반의 OCR(Optical Character Recognition) 애플리케이션입니다. 이미지를 업로드하면 텍스트를 자동으로 추출합니다.

## 주요 기능

- 📷 이미지 업로드 및 미리보기
- 🔤 한국어, 영어, 한영 혼합 텍스트 인식
- 💾 추출된 텍스트 다운로드
- 📊 추출 결과 통계 (문자 수, 단어 수)
- 🎨 직관적인 웹 인터페이스

## 설치 방법

### 1. Tesseract OCR 설치

이 앱은 Tesseract OCR 엔진이 필요합니다.

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr tesseract-ocr-kor
```

**macOS:**
```bash
brew install tesseract tesseract-lang
```

**Windows:**
- [Tesseract GitHub 릴리스](https://github.com/UB-Mannheim/tesseract/wiki)에서 설치 파일 다운로드
- 설치 후 시스템 PATH에 추가

### 2. Python 패키지 설치

```bash
pip install -r requirements.txt
```

### 3. 앱 실행

```bash
streamlit run streamlit_app.py
```

## 사용 방법

1. 웹 브라우저에서 앱이 자동으로 열립니다
2. 이미지 파일을 업로드합니다 (PNG, JPG, JPEG, BMP, TIFF 지원)
3. 사이드바에서 OCR 언어를 선택합니다
4. "텍스트 추출 시작" 버튼을 클릭합니다
5. 추출된 텍스트를 확인하고 필요시 다운로드합니다

## 기술 스택

- **Streamlit**: 웹 인터페이스
- **Tesseract OCR**: 텍스트 인식 엔진
- **pytesseract**: Tesseract Python 래퍼
- **Pillow**: 이미지 처리
- **OpenCV**: 이미지 전처리

## 팁

- 명확하고 선명한 이미지를 사용하면 인식률이 높아집니다
- 텍스트가 수평으로 정렬된 이미지가 더 정확합니다
- 한글과 영어가 섞인 경우 'kor+eng' 언어를 선택하세요
