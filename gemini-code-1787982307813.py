import streamlit as st
import re

st.set_page_config(page_title="서논술형 자동 채점 시스템", layout="wide")

st.title("📝 [2회고사 대비] 서·논술형 답안 자동 채점 시스템")
st.caption("제공된 채점 기준표 및 오개념 검증 로직 기반 자동 평가 시스템")

# -------------------------------------------------------------------
# [채점 함수 모듈]
# -------------------------------------------------------------------

def evaluate_set1(q1_1, q1_2, q1_3, q2_1, q2_2, q3_1_ans, q3_1_eff, q3_2_ans, q3_2_eff):
    score = 0
    feedback = []

    # [문항 1] 요약표 채우기 (총 3점)
    # (1) 쉬운 과제
    if any(k in q1_1 for k in ["쉬운", "부담 없는", "친숙한", "노력이 필요 없는"]):
        score += 1
        feedback.append("1-(1) 정답: 과제의 난이도(쉬움)를 올바르게 제시했습니다.")
    else:
        feedback.append("1-(1) 오답: '쉬운 과제' 또는 '부담 없는 과제' 등 과제의 난이도가 제시되어야 합니다.")

    # (2) 혼자 집중
    if "혼자" in q1_2 and any(k in q1_2 for k in ["집중", "연습", "공부", "시간"]):
        score += 1
        feedback.append("1-(2) 정답: '혼자' 집중하여 학습하는 방식을 적절히 포함했습니다.")
    else:
        feedback.append("1-(2) 오답: '혼자'서 '집중/연습'한다는 환경 및 학습 방식이 포함되어야 합니다.")

    # (3) 사회적 억제
    if "사회적 억제" in q1_3:
        score += 1
        feedback.append("1-(3) 정답: 학술 용어 '사회적 억제'를 정확히 명시했습니다.")
    else:
        feedback.append("1-(3) 오답: 정답은 '사회적 억제'입니다. 정확한 용어가 표기되어야 합니다.")

    # [문항 2] 설명문 작성 (총 4점)
    # 오개념 검증: (1)번(쉬운 과제)에 '혼자 해야 한다'거나 (2)번(어려운 과제)에 '함께 해야 한다'고 쓰면 오답
    q2_1_m = re.search(r'\((.*?)\)', q2_1)
    q2_2_m = re.search(r'\((.*?)\)', q2_2)

    if not q2_1_m or not q2_2_m:
        feedback.append("2번 문항 감점: 문장 끝 괄호 안에 사용한 설명 방법의 명칭을 명시해야 합니다. 예: (예시)")
    else:
        m1, m2 = q2_1_m.group(1).strip(), q2_2_m.group(1).strip()
        if m1 == m2:
            feedback.append("2번 문항 감점: (1)과 (2)에 서로 다른 설명 방법을 사용하여야 합니다.")
        else:
            # 오개념 체크
            if "혼자" in q2_1 or "함께" in q2_2:
                feedback.append("2번 문항 오답: 오개념 발견. 쉬운 과제는 '함께/촉진', 어려운 과제는 '혼자/억제'와 연결되어야 합니다.")
            else:
                score += 4
                feedback.append(f"2번 문항 만점: 설명 방법({m1}, {m2})을 올바르게 활용하고 논리 방향이 명확합니다.")

    # [문항 3] 영상 기획안 (총 4점)
    # 시각
    if "혼자" in q3_1_ans and any(k in q3_1_eff for k in ["집중", "자극", "차분"]):
        score += 2
        feedback.append("3-(1) 시각 요소 정답: '혼자' 집중할 수 있는 연출과 자극 차단 효과가 명확합니다.")
    else:
        feedback.append("3-(1) 시각 요소 감점: 연출에 '혼자' 있음이 드러나야 하며, 효과에 '차분함/집중'이 기술되어야 합니다.")

    # 청각
    if any(k in q3_2_ans for k in ["고요", "정적", "소리 없음", "책장", "잔 잔"]):
        score += 2
        feedback.append("3-(2) 청각 요소 정답: 조용하고 정적을 연출하여 집중 환경 효과를 표현했습니다.")
    else:
        feedback.append("3-(2) 청각 요소 감점: 정적을 만드는 청각 연출 및 환경 집중 효과가 드러나야 합니다.")

    return score, feedback


# -------------------------------------------------------------------
# [Streamlit 화면 구성 UI]
# -------------------------------------------------------------------

selected_set = st.sidebar.selectbox("채점할 문항 세트를 선택하세요", ["세트 1 (사회적 촉진/억제)", "세트 2 (정전기의 특징)", "세트 3 (AI 그림과 예술)"])

if selected_set == "세트 1 (사회적 촉진/억제)":
    st.subheader("📌 [세트 1] 서·논술형 답안 입력")
    
    st.markdown("### [서·논술형 1] 요약표 채우기")
    col1, col2, col3 = st.columns(3)
    with col1:
        q1_1 = st.text_input("(1) 빈칸 답안", placeholder="예: 비교적 쉬운 과제")
    with col2:
        q1_2 = st.text_input("(2) 빈칸 답안", placeholder="예: 차분하게 혼자 집중하는 시간을 가짐")
    with col3:
        q1_3 = st.text_input("(3) 빈칸 답안", placeholder="예: 사회적 억제")

    st.markdown("---")
    st.markdown("### [서·논술형 2] 설명문 작성하기")
    st.caption("※ 각 문장 끝 괄호 안에 설명 방법 명칭을 포함해 주세요. (예: (예시), (대조))")
    q2_1 = st.text_area("(1) 문장 작성", placeholder="쉬운 과제는 커피숍 등에서 다른 사람들과 함께할 때 효율이 올라갑니다. (예시)")
    q2_2 = st.text_area("(2) 문장 작성", placeholder="반면 어려운 과제는 혼자 차분히 집중하는 시간을 가져야 학습 효율이 높아집니다. (대조)")

    st.markdown("---")
    st.markdown("### [서·논술형 3] 영상 기획안 작성하기")
    col_v1, col_v2 = st.columns(2)
    with col_v1:
        q3_1_ans = st.text_input("(1) 시각 요소(Ⓐ) 연출", placeholder="독서실에서 한 학생이 책상에 혼자 앉아 공부에 몰두함")
        q3_1_eff = st.text_input("시각 요소(Ⓐ) 효과", placeholder="혼자 차분히 집중해야 하는 학습 환경임을 보여줌")
    with col_v2:
        q3_2_ans = st.text_input("(2) 청각 요소(Ⓑ) 연출", placeholder="배경음 없이 정갈하게 책장 넘기는 소리만 작게 깔아줌")
        q3_2_eff = st.text_input("청각 요소(Ⓑ) 효과", placeholder="주변 자극을 줄여 차분히 깊게 생각할 수 있게 함")

    if st.button("세트 1 채점하기", type="primary"):
        score, feedback = evaluate_set1(q1_1, q1_2, q1_3, q2_1, q2_2, q3_1_ans, q3_1_eff, q3_2_ans, q3_2_eff)
        st.subheader(f"💯 총점: {score} / 11점")
        for fb in feedback:
            if "정답" in fb or "만점" in fb:
                st.success(fb)
            else:
                st.error(fb)

elif selected_set == "세트 2 (정전기의 특징)":
    st.subheader("📌 [세트 2] 서·논술형 답안 입력")
    st.info("세트 2 채점 로직이 작동 준비 중입니다. 동일한 오개념 교차 검증 모듈이 포함됩니다.")

elif selected_set == "세트 3 (AI 그림과 예술)":
    st.subheader("📌 [세트 3] 서·논술형 답안 입력")
    st.info("세트 3 채점 로직이 작동 준비 중입니다. 동일한 오개념 교차 검증 모듈이 포함됩니다.")