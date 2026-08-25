import streamlit as st
import time

# 웹 페이지 기본 설정
st.set_page_config(page_title="새마을 챗봇", page_icon="🌿", layout="centered")

# 7080 레트로 & 새마을금고 스타일 CSS 주입
retro_css = """
<style>
    /* 80년대 레트로 픽셀 폰트 (둥근모꼴) 적용 */
    @font-face {
        font-family: 'DungGeunMo';
        src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_six@1.2/DungGeunMo.woff') format('woff');
        font-weight: normal;
        font-style: normal;
    }
    
    * {
        font-family: 'DungGeunMo', sans-serif !important;
    }

    /* 전체 배경을 누런빛이 도는 갱지 느낌으로 */
    .stApp {
        background-color: #F9F8ED; 
    }

    /* 제목 및 강조 색상을 새마을 녹색으로 */
    h1, h2, h3, h4, h5, h6, .css-10trblm {
        color: #007A3E !important; 
    }

    /* 챗봇 타이틀 배너 */
    .retro-banner {
        background-color: #007A3E;
        color: white;
        padding: 15px;
        text-align: center;
        font-size: 24px;
        border: 4px solid #005B2E;
        margin-bottom: 20px;
    }

    /* 채팅 메시지 박스를 투박하고 각지게 (7080 감성) */
    .stChatMessage {
        border: 2px solid #007A3E !important;
        border-radius: 0px !important;
        background-color: #FFFFFF !important;
        box-shadow: 3px 3px 0px #007A3E;
        margin-bottom: 15px;
    }
</style>
"""
st.markdown(retro_css, unsafe_allow_html=True)

# 레트로 타이틀 배너 출력
st.markdown('<div class="retro-banner">🌿 잘 살아보세! 새마을 챗-봇 🌿</div>', unsafe_allow_html=True)
st.caption("근면·자조·협동의 정신으로 모시겠읍니다.")

# 초기 인사말 설정 (7080 감성)
initial_greeting = "어서오시지요! 땀 흘려 모은 돈, 든든하게 지켜드리는 새마을 챗-봇이여요. 예금, 대출 등 무엇이든 물어보시지요."

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": initial_greeting}]

# 기존 채팅 기록 출력
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 7080 맞춤형 키워드 봇 로직
def generate_retro_response(user_text):
    text = user_text.replace(" ", "")
    if "예금" in text or "저축" in text or "적금" in text:
        return "티끌 모아 태산 아니겠읍니까! 알뜰한 저축으로 내 집 마련의 꿈을 이뤄보시지요. 우리 금고의 현재 정기예금 이율은 연 15%로 아주 쏠쏠하답니다."
    elif "대출" in text or "돈" in text or "빌리" in text:
        return "소라도 팔고 오셨능교? 농기계 마련 대출이나 경운기 구입 자금이라면 조합장님 도장 받고 바로 내어드리겠읍니다."
    elif "안녕" in text or "인사" in text:
        return "반갑읍니다! 식사는 하셨능교? 보릿고개도 넘긴 우리네 정, 새마을 챗봇이 함께 하겠읍니다."
    elif "이름" in text:
        return "제 이름은 새마을 챗-봇이여요. 전자계산기보다 똑똑하다고 소문이 자자하지요."
    else:
        return f"거참, '{user_text}'라 하셨능교? 제가 아직 배우는 중이라 잘 모르겠읍니다. 급하신 용건이면 삐삐 쳐 주시어요. (012-486-1004)"

# 하단 입력창
if prompt := st.chat_input("이곳에 타-자를 쳐 주시어요."):
    
    # 1. 사용자 메시지 출력 및 저장
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 2. 레트로 챗봇 응답 생성
    response = generate_retro_response(prompt)
    
    # 3. 챗봇 메시지 출력 (타이핑 효과)
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        # 텔레타이프(타자기) 느낌을 위해 쪼개서 출력
        for chunk in response.split():
            full_response += chunk + " "
            time.sleep(0.08) # 타자기 느낌을 위해 약간 느리게
            message_placeholder.markdown(full_response + " █")
            
        message_placeholder.markdown(full_response)
    
    st.session_state.messages.append({"role": "assistant", "content": full_response})
