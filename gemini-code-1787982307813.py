import streamlit as st
import re

st.set_page_config(page_title="서논술형 자동 채점 시스템", layout="wide")

st.title("📝 [2회고사 대비] 서·논술형 답안 자동 채점 시스템")
st.caption("제공된 채점 기준표 및 오개념 검증 로직 기반 자동 평가 시스템")

# -------------------------------------------------------------------
# [채점 로직 함수 모듈]
# -------------------------------------------------------------------

# [세트 1] 채점 로직
def evaluate_set1(q1_1, q1_2, q1_3, q2_1, q2_2, q3_1_ans, q3_1_eff, q3_2_ans, q3_2_eff):
    score = 0
    feedback = []

    # [문항 1] 요약표 채우기 (3점)
    if any(k in q1_1 for k in ["쉬운", "부담 없는", "친숙한", "노력이 필요 없는"]):
        score += 1
        feedback.append("1-(1) 정답: 과제의 난이도(쉬움)를 올바르게 제시했습니다.")
    else:
        feedback.append("1-(1) 오답: '쉬운 과제' 또는 '부담 없는 과제' 등 과제의 난이도가 제시되어야 합니다.")

    if "혼자" in q1_2 and any(k in q1_2 for k in ["집중", "연습", "공부", "시간"]):
        score += 1
        feedback.append("1-(2) 정답: '혼자' 집중하여 학습하는 방식을 적절히 포함했습니다.")
    else:
        feedback.append("1-(2) 오답: '혼자'서 '집중/연습'한다는 환경 및 학습 방식이 포함되어야 합니다.")

    if "사회적 억제" in q1_3:
        score += 1
        feedback.append("1-(3) 정답: 학술 용어 '사회적 억제'를 정확히 명시했습니다.")
    else:
        feedback.append("1-(3) 오답: 정답은 '사회적 억제'입니다. 정확한 용어가 표기되어야 합니다.")

    # [문항 2] 설명문 작성 (4점)
    q2_1_m = re.search(r'\((.*?)\)', q2_1)
    q2_2_m = re.search(r'\((.*?)\)', q2_2)

    if not q2_1_m or not q2_2_m:
        feedback.append("2번 문항 감점: 문장 끝 괄호 안에 사용한 설명 방법의 명칭을 명시해야 합니다. 예: (예시)")
    else:
        m1, m2 = q2_1_m.group(1).strip(), q2_2_m.group(1).strip()
        if m1 == m2:
            feedback.append("2번 문항 감점: (1)과 (2)에 서로 다른 설명 방법을 사용하여야 합니다.")
        else:
            if "혼자" in q2_1 or "함께" in q2_2:
                feedback.append("2번 문항 오답: 오개념 발견. 쉬운 과제는 '함께/촉진', 어려운 과제는 '혼자/억제'와 연결되어야 합니다.")
            else:
                score += 4
                feedback.append(f"2번 문항 만점: 설명 방법({m1}, {m2})을 올바르게 활용하고 논리 방향이 명확합니다.")

    # [문항 3] 영상 기획안 (4점)
    if "혼자" in q3_1_ans and any(k in q3_1_eff for k in ["집중", "자극", "차분"]):
        score += 2
        feedback.append("3-(1) 시각 요소 정답: '혼자' 집중할 수 있는 연출과 자극 차단 효과가 명확합니다.")
    else:
        feedback.append("3-(1) 시각 요소 감점: 연출에 '혼자' 있음이 드러나야 하며, 효과에 '차분함/집중'이 기술되어야 합니다.")

    if any(k in q3_2_ans for k in ["고요", "정적", "소리 없음", "책장", "잔잔"]):
        score += 2
        feedback.append("3-(2) 청각 요소 정답: 조용하고 정적을 연출하여 집중 환경 효과를 표현했습니다.")
    else:
        feedback.append("3-(2) 청각 요소 감점: 정적을 만드는 청각 연출 및 환경 집중 효과가 드러나야 합니다.")

    return score, feedback


# [세트 2] 채점 로직
def evaluate_set2(q1_1, q1_2, q1_3, q2_1, q2_2, q3_1_ans, q3_1_eff, q3_2_ans, q3_2_eff):
    score = 0
    feedback = []

    # [문항 1] 요약표 (3점)
    if "고여 있는 물" in q1_1 or "고인 물" in q1_1:
        score += 1
        feedback.append("1-(1) 정답: 정전기의 비유적 표현(고여 있는 물)을 올바르게 작성했습니다.")
    else:
        feedback.append("1-(1) 오답: '고여 있는 물' 또는 '높은 곳에 고여 있는 물'이 포함되어야 합니다.")

    if any(k in q1_2 for k in ["이동하지 않", "머물러", "정지"]):
        score += 1
        feedback.append("1-(2) 정답: 전하의 정지/머무름 상태를 명확히 서술했습니다.")
    else:
        feedback.append("1-(2) 오답: 전하가 '이동하지 않고 머물러 있음'이 드러나야 합니다.")

    if "위험하지" in q1_3 or "위험이 없" in q1_3 or "피해가 없" in q1_3:
        score += 1
        feedback.append("1-(3) 정답: 정전기의 위험성 여부를 올바르게 작성했습니다.")
    else:
        feedback.append("1-(3) 오답: '위험하지 않음' 또는 '피해가 없음' 내용이 명시되어야 합니다.")

    # [문항 2] 설명문 (4점)
    q2_1_m = re.search(r'\((.*?)\)', q2_1)
    q2_2_m = re.search(r'\((.*?)\)', q2_2)

    if not q2_1_m or not q2_2_m:
        feedback.append("2번 문항 감점: 문장 끝 괄호 안에 설명 방법 명칭을 포함해야 합니다. 예: (정의)")
    else:
        m1, m2 = q2_1_m.group(1).strip(), q2_2_m.group(1).strip()
        if m1 == m2:
            feedback.append("2번 문항 감점: (1)과 (2)에 서로 다른 설명 방법을 활용해야 합니다.")
        else:
            score += 4
            feedback.append(f"2번 문항 만점: 설명 방법({m1}, {m2})을 적절히 명시하고 논리가 자연스럽습니다.")

    # [문항 3] 영상 기획안 (4점)
    if any(k in q3_1_ans for k in ["고여", "멈춰", "정지", "높은"]) and any(k in q3_1_eff for k in ["이동하지", "머물", "상태"]):
        score += 2
        feedback.append("3-(1) 시각 요소 정답: 멈춰 있는 물 연출과 전하의 정지 상태 효과를 시각화했습니다.")
    else:
        feedback.append("3-(1) 시각 요소 감점: 고여/멈춰 있는 물 연출과 전하의 머무름 상태 효과가 드러나야 합니다.")

    if any(k in q3_2_ans for k in ["무음", "고요", "조용", "정적"]) and any(k in q3_2_eff for k in ["위험하지 않", "조용", "정"]):
        score += 2
        feedback.append("3-(2) 청각 요소 정답: 고요한 무음 연출과 안전함/정(靜)의 효과를 잘 표현했습니다.")
    else:
        feedback.append("3-(2) 청각 요소 감점: 정적 연출과 함께 위험하지 않은 특성 또는 조용한 효과가 제시되어야 합니다.")

    return score, feedback


# [세트 3] 채점 로직
def evaluate_set3(q1_1, q1_2, q1_3, q2_1, q2_2, q3_1_ans, q3_1_eff, q3_2_ans, q3_2_eff):
    score = 0
    feedback = []

    # [문항 1] 요약표 (3점)
    if "로봇" in q1_1 and "피겨" in q1_1:
        score += 1
        feedback.append("1-(1) 정답: 비유 대상(피겨 연기 로봇)을 올바르게 제시했습니다.")
    else:
        feedback.append("1-(1) 오답: '실수 없이 피겨 스케이팅을 해내는 로봇' 내용이 들어가지 않았습니다.")

    if any(k in q1_2 for k in ["어렵다", "아니다", "X"]) and any(k in q1_2 for k in ["감정", "철학", "이야기", "경험"]):
        score += 1
        feedback.append("1-(2) 정답: 예술로 보기 어렵다는 판단과 근거(감정/철학 부재)를 정확히 기재했습니다.")
    else:
        feedback.append("1-(2) 오답: 예술로 보기 어렵다는 내용과 함께 '감정/철학이 없음'이라는 근거가 표기되어야 합니다.")

    if any(k in q1_3 for k in ["변화", "범주", "확장", "상징"]):
        score += 1
        feedback.append("1-(3) 정답: 미술계 변화 및 예술 범주 확장이라는 가치를 잘 서술했습니다.")
    else:
        feedback.append("1-(3) 오답: '미술계 변화' 또는 '예술 범주 확장'의 상징적 가치가 포함되어야 합니다.")

    # [문항 2] 설명문 (4점)
    q2_1_m = re.search(r'\((.*?)\)', q2_1)
    q2_2_m = re.search(r'\((.*?)\)', q2_2)

    if not q2_1_m or not q2_2_m:
        feedback.append("2번 문항 감점: 문장 끝 괄호 표기((정의), (대조) 등)를 누락하지 마세요.")
    else:
        m1, m2 = q2_1_m.group(1).strip(), q2_2_m.group(1).strip()
        if m1 == m2:
            feedback.append("2번 문항 감점: (1)과 (2)에 동일한 설명 방법이 중복 사용되었습니다.")
        else:
            score += 4
            feedback.append(f"2번 문항 만점: 설명 방법({m1}, {m2})을 제대로 표시하고 비교 논리가 우수합니다.")

    # [문항 3] 영상 기획안 (4점)
    if any(k in q3_1_ans for k in ["선수", "화가", "땀", "눈물", "표정", "노력"]) and any(k in q3_1_eff for k in ["감정", "철학", "경험", "관점"]):
        score += 2
        feedback.append("3-(1) 시각 요소 정답: 인간의 노력/표정 연출 및 감정/철학 전달 효과가 명확합니다.")
    else:
        feedback.append("3-(1) 시각 요소 감점: 인간의 노력/표정이 시각화되고, 작가의 감정/경험 전달 효과가 포함되어야 합니다.")

    if any(k in q3_2_ans for k in ["웅장", "오케스트라", "숨소리", "음악"]) and any(k in q3_2_eff for k in ["울림", "감동", "가치"]):
        score += 2
        feedback.append("3-(2) 청각 요소 정답: 감동적인 음향 연출과 마음의 울림 효과를 잘 서술했습니다.")
    else:
        feedback.append("3-(2) 청각 요소 감점: 감동을 주는 청각 연출과 마음에 울림을 주는 효과가 들어가야 합니다.")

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

    with st.expander("💡 [작성 도움말] 설명 방법별 예시 답안 보기 (클릭)"):
        st.markdown("""
        **주어진 첫 문장:** *과제의 특성과 난이도에 따라 우리의 학습 효율을 높이는 방법은 다르게 적용되어야 한다.*

        * **예시 1 (예시 + 대조 조합)**
          * **(1)** 예를 들어 비교적 쉬운 취미 생활이나 과제를 할 때는 커피숍이나 도서관 등에서 타인과 함께하는 것이 효율적입니다. **(예시)**
          * **(2)** 반면 지나치게 어렵고 복잡한 과제는 타인의 존재가 학습을 방해하므로 차분히 혼자 집중해야 합니다. **(대조)**
        
        * **예시 2 (정의 + 인과 조합)**
          * **(1)** 사회적 촉진이란 타인과 함께 있을 때 수행 능률이 올라가는 현상을 의미합니다. **(정의)**
          * **(2)** 어렵거나 익숙하지 않은 과제는 다른 사람과 함께할 때 부담을 줄 수 있으므로 혼자 차분히 연습해야 학습 효율이 올라갑니다. **(인과)**
        """)

    q2_1 = st.text_area("(1) 문장 작성", placeholder="예: 쉬운 과제는 커피숍 등에서 다른 사람들과 함께할 때 효율이 올라갑니다. (예시)")
    q2_2 = st.text_area("(2) 문장 작성", placeholder="예: 반면 어려운 과제는 혼자 차분히 집중하는 시간을 가져야 학습 효율이 높아집니다. (대조)")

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
    
    st.markdown("### [서·논술형 1] 요약표 채우기")
    col1, col2, col3 = st.columns(3)
    with col1:
        q1_1 = st.text_input("(1) 빈칸 답안", placeholder="예: 높은 곳에 고여 있는 물")
    with col2:
        q1_2 = st.text_input("(2) 빈칸 답안", placeholder="예: 전하가 이동하지 않고 머물러 있음")
    with col3:
        q1_3 = st.text_input("(3) 빈칸 답안", placeholder="예: 전압은 높지만 위험하지는 않음")

    st.markdown("---")
    st.markdown("### [서·논술형 2] 설명문 작성하기")
    st.caption("※ 각 문장 끝 괄호 안에 설명 방법 명칭을 포함해 주세요. (예: (정의), (비교와 대조))")

    with st.expander("💡 [작성 도움말] 설명 방법별 예시 답안 보기 (클릭)"):
        st.markdown("""
        **주어진 첫 문장:** *겨울철에 흔히 겪는 정전기는 우리가 평소 집에서 사용하는 전기와는 다른 뚜렷한 특징이 있다.*

        * **예시 1 (정의 + 비교와 대조 조합)**
          * **(1)** 정전기란 전하가 정지 상태로 있어 이동하지 않고 머물러 있는 전기를 뜻합니다. **(정의)**
          * **(2)** 실생활 전기가 '흐르는 물'이라면 정전기는 '고여 있는 물'과 같아서 전압이 높아도 위험하지 않습니다. **(비교와 대조)**
        
        * **예시 2 (인과 + 예시 조합)**
          * **(1)** 정전기는 전하가 이동하지 않고 머물러 있기 때문에 전압이 높아도 감전 등 피해가 없습니다. **(인과)**
          * **(2)** 예를 들어 어마어마하게 높은 곳에 고여 있는 물이 떨어지지 않고 머무는 것과 같습니다. **(예시)**
        """)

    q2_1 = st.text_area("(1) 문장 작성", placeholder="예: 정전기란 전하가 이동하지 않고 머물러 있는 전기를 의미합니다. (정의)")
    q2_2 = st.text_area("(2) 문장 작성", placeholder="예: 실생활 전기가 흐르는 물이라면 정전기는 고여 있는 물과 같아 위험하지 않습니다. (비교와 대조)")

    st.markdown("---")
    st.markdown("### [서·논술형 3] 영상 기획안 작성하기")
    col_v1, col_v2 = st.columns(2)
    with col_v1:
        q3_1_ans = st.text_input("(1) 시각 요소(Ⓐ) 연출", placeholder="높은 절벽 끝에 물이 떨어지지 않고 정지해 있는 화면")
        q3_1_eff = st.text_input("시각 요소(Ⓐ) 효과", placeholder="전하가 이동하지 않고 머물러 있음을 시각화함")
    with col_v2:
        q3_2_ans = st.text_input("(2) 청각 요소(Ⓑ) 연출", placeholder="물소리를 없애고 아주 고요한 무음 상태로 연출함")
        q3_2_eff = st.text_input("청각 요소(Ⓑ) 효과", placeholder="움직이지 않아 조용하고 위험하지 않은 특성을 드러냄")

    if st.button("세트 2 채점하기", type="primary"):
        score, feedback = evaluate_set2(q1_1, q1_2, q1_3, q2_1, q2_2, q3_1_ans, q3_1_eff, q3_2_ans, q3_2_eff)
        st.subheader(f"💯 총점: {score} / 11점")
        for fb in feedback:
            if "정답" in fb or "만점" in fb:
                st.success(fb)
            else:
                st.error(fb)

elif selected_set == "세트 3 (AI 그림과 예술)":
    st.subheader("📌 [세트 3] 서·논술형 답안 입력")
    
    st.markdown("### [서·논술형 1] 요약표 채우기")
    col1, col2, col3 = st.columns(3)
    with col1:
        q1_1 = st.text_input("(1) 빈칸 답안", placeholder="예: 실수 없이 완벽하게 피겨 스케이팅을 해내는 로봇")
    with col2:
        q1_2 = st.text_input("(2) 빈칸 답안", placeholder="예: 감정이 없고 철학이나 이야기가 없어서 예술로 보기 어렵다.")
    with col3:
        q1_3 = st.text_input("(3) 빈칸 답안", placeholder="예: 미술계에 변화를 주고 예술 범주를 확장하는 상징적 가치가 있다.")

    st.markdown("---")
    st.markdown("### [서·논술형 2] 설명문 작성하기")
    st.caption("※ 각 문장 끝 괄호 안에 설명 방법 명칭을 포함해 주세요. (예: (정의), (대조))")

    with st.expander("💡 [작성 도움말] 설명 방법별 예시 답안 보기 (클릭)"):
        st.markdown("""
        **주어진 첫 문장:** *인공 지능이 그린 그림이 늘어나는 요즘, 우리는 이 작품들을 어떤 눈으로 바라봐야 할지 올바르게 생각해야 한다.*

        * **예시 1 (정의 + 대조 조합)**
          * **(1)** 인간의 예술 작품이란 작가의 경험과 감정, 고유한 철학을 담아 감동을 주는 행위입니다. **(정의)**
          * **(2)** 반면 인공 지능의 그림은 감정이나 독자적 이야기가 없어 예술로 보기는 어렵지만 범주를 확장하는 상징적 가치가 있습니다. **(대조)**
        
        * **예시 2 (인과 + 예시 조합)**
          * **(1)** 인간의 작품에는 노력과 삶의 관점이 녹아 있으므로 감상자의 마음에 큰 울림을 줍니다. **(인과)**
          * **(2)** 예컨대 올림픽 피겨 선수가 땀 흘려 선보이는 연기처럼 완벽한 로봇의 기술과는 다른 감동이 존재합니다. **(예시)**
        """)

    q2_1 = st.text_area("(1) 문장 작성", placeholder="예: 인간의 예술 작품에는 작가의 감정과 철학이 담겨 있어 감동을 줍니다. (인과)")
    q2_2 = st.text_area("(2) 문장 작성", placeholder="예: 반면 AI 그림은 감정이 없어 예술은 아니지만 범주를 넓히는 가치가 있습니다. (대조)")

    st.markdown("---")
    st.markdown("### [서·논술형 3] 영상 기획안 작성하기")
    col_v1, col_v2 = st.columns(2)
    with col_v1:
        q3_1_ans = st.text_input("(1) 시각 요소(Ⓐ) 연출", placeholder="피겨 선수가 땀 흘려 연기하고 감격의 눈물을 흘리는 표정")
        q3_1_eff = st.text_input("시각 요소(Ⓐ) 효과", placeholder="작가의 감정과 노력, 삶의 경험이 담겨 있음을 보여줌")
    with col_v2:
        q3_2_ans = st.text_input("(2) 청각 요소(Ⓑ) 연출", placeholder="웅장하고 감동적인 오케스트라 음악과 숨소리를 들려줌")
        q3_2_eff = st.text_input("청각 요소(Ⓑ) 효과", placeholder="보는 이의 마음에 깊은 울림과 감동을 전해줌")

    if st.button("세트 3 채점하기", type="primary"):
        score, feedback = evaluate_set3(q1_1, q1_2, q1_3, q2_1, q2_2, q3_1_ans, q3_1_eff, q3_2_ans, q3_2_eff)
        st.subheader(f"💯 총점: {score} / 11점")
        for fb in feedback:
            if "정답" in fb or "만점" in fb:
                st.success(fb)
            else:
                st.error(fb)
