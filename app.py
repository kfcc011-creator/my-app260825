import streamlit as st
import time

# 웹 페이지 제목 설정
st.title("🤖 간단한 스트림릿 챗봇")

# 세션 상태(session_state)에 채팅 기록 저장 초기화
if "messages" not in st.session_state:
    st.session_state.messages = []

# 기존 채팅 기록을 화면에 출력
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 하단에 사용자 입력창 생성
if prompt := st.chat_input("메시지를 입력하세요."):
    
    # 1. 사용자 메시지를 화면에 출력하고 기록에 추가
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 2. 챗봇의 가상 응답 생성 (간단한 에코봇 형태)
    response = f"당신은 '{prompt}'라고 말씀하셨군요! 저는 아직 간단한 메아리 챗봇입니다."
    
    # 3. 챗봇 메시지를 화면에 출력하고 기록에 추가 (타이핑 효과 적용)
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        # 단어 단위로 쪼개서 타이핑 애니메이션 효과 주기
        for chunk in response.split():
            full_response += chunk + " "
            time.sleep(0.05)
            message_placeholder.markdown(full_response + "▌")
        
        # 최종 메시지 출력
        message_placeholder.markdown(full_response)
    
    st.session_state.messages.append({"role": "assistant", "content": full_response})
