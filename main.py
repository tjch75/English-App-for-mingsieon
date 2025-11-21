import streamlit as st
import google.generativeai as genai
import os

# 1. 금고에서 열쇠 꺼내기
# (만약 에러가 나면 Secrets에 저장한 이름이 맞는지 확인하세요!)
try:
    api_key = os.environ['GEMINI_API_KEY']
    genai.configure(api_key=api_key)
except KeyError:
    st.error("열쇠(API Key)를 찾을 수 없어요! Secrets 설정을 확인해주세요.")

st.title("우주 최강 영어 앱 🚀")

# 2. 버튼을 누르면 AI가 글짓기 시작!
if st.button("영어 지문 만들기 ✨"):
    with st.spinner("AI 선생님이 글을 쓰고 있어요..."):
        try:
            # AI 모델 불러오기
            model = genai.GenerativeModel('gemini-pro')
            # AI에게 명령하기
            response = model.generate_content("초등학교 4학년 수준의 흥미진진한 우주 모험 이야기를 영어로 3문장만 써줘. 그리고 한글 해석도 밑에 달아줘.")
            
            # 결과 보여주기
            st.success("완성!")
            st.write(response.text)
        except Exception as e:
            st.error(f"오류가 났어요: {e}")
