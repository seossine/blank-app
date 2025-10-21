import streamlit as st
import pytesseract
from PIL import Image
import io

# 페이지 설정
st.set_page_config(
    page_title="OCR 이미지 텍스트 추출",
    page_icon="📄",
    layout="wide"
)

st.title("📄 OCR 이미지 텍스트 추출")
st.write("이미지를 업로드하면 텍스트를 자동으로 추출합니다.")

# 사이드바 설정
st.sidebar.header("설정")
language = st.sidebar.selectbox(
    "OCR 언어 선택",
    ["kor+eng", "eng", "kor"],
    help="kor: 한국어, eng: 영어, kor+eng: 한국어+영어"
)

# 파일 업로더
uploaded_file = st.file_uploader(
    "이미지 파일을 업로드하세요",
    type=["png", "jpg", "jpeg", "bmp", "tiff"],
    help="지원 형식: PNG, JPG, JPEG, BMP, TIFF"
)

if uploaded_file is not None:
    # 두 개의 컬럼 생성
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📷 업로드된 이미지")
        # 이미지 표시
        image = Image.open(uploaded_file)
        st.image(image, use_container_width=True)

        # 이미지 정보
        st.caption(f"이미지 크기: {image.size[0]} x {image.size[1]} pixels")
        st.caption(f"이미지 형식: {image.format}")

    with col2:
        st.subheader("📝 추출된 텍스트")

        # OCR 실행 버튼
        if st.button("텍스트 추출 시작", type="primary"):
            with st.spinner("텍스트를 추출하는 중..."):
                try:
                    # OCR 실행
                    extracted_text = pytesseract.image_to_string(
                        image,
                        lang=language
                    )

                    if extracted_text.strip():
                        # 추출된 텍스트 표시
                        st.text_area(
                            "추출 결과",
                            extracted_text,
                            height=400
                        )

                        # 다운로드 버튼
                        st.download_button(
                            label="📥 텍스트 파일로 다운로드",
                            data=extracted_text,
                            file_name="extracted_text.txt",
                            mime="text/plain"
                        )

                        # 통계 정보
                        st.success("✅ 텍스트 추출 완료!")
                        st.info(f"추출된 문자 수: {len(extracted_text)} 자")
                        st.info(f"추출된 단어 수: {len(extracted_text.split())} 개")
                    else:
                        st.warning("⚠️ 이미지에서 텍스트를 찾을 수 없습니다.")

                except Exception as e:
                    st.error(f"❌ 오류 발생: {str(e)}")
                    st.info("Tesseract OCR이 설치되어 있는지 확인하세요.")

else:
    # 사용 방법 안내
    st.info("👆 위의 파일 업로더에서 이미지를 선택하세요.")

    with st.expander("사용 방법"):
        st.markdown("""
        ### 📖 사용 가이드

        1. **이미지 업로드**: 상단의 파일 업로더에서 이미지 파일을 선택합니다.
        2. **언어 선택**: 왼쪽 사이드바에서 OCR 언어를 선택합니다.
        3. **텍스트 추출**: '텍스트 추출 시작' 버튼을 클릭합니다.
        4. **결과 확인**: 추출된 텍스트를 확인하고 필요시 다운로드합니다.

        ### 💡 팁
        - 명확하고 선명한 이미지일수록 정확도가 높습니다.
        - 이미지의 텍스트가 수평으로 정렬되어 있으면 더 좋습니다.
        - 한글과 영어가 섞인 경우 'kor+eng'를 선택하세요.
        """)
