import streamlit as st


# =========================================================
# 기본 설정
# =========================================================

st.set_page_config(
    page_title="함수 탐구 실험실",
    page_icon="🔍",
    layout="wide"
)


st.title("🔍 함수 탐구 실험실")

st.write(
    "여러 가지 입력과 출력을 직접 바꾸어 보면서 "
    "두 양 사이에 어떤 관계가 있는지 탐구해 봅시다."
)

st.info(
    "💡 정답을 먼저 찾으려고 하지 말고, "
    "값을 여러 번 바꾸면서 나타나는 현상을 관찰해 보세요."
)


# =========================================================
# 탐구 1
# =========================================================

st.divider()

st.header("탐구 1. 하나를 선택해 보세요")

st.write(
    "자판기의 번호를 하나 선택하고 "
    "어떤 음료가 나오는지 확인해 보세요."
)


# ---------------------------------------------------------
# 자판기 데이터
# ---------------------------------------------------------

vending_machine = {
    1: "🥤 콜라",
    2: "🍊 오렌지주스",
    3: "💧 생수",
    4: "🥛 우유",
    5: "🍋 레몬에이드"
}


drink_number = st.select_slider(
    "자판기 번호",
    options=[1, 2, 3, 4, 5],
    value=1,
    key="drink_number"
)


st.subheader("결과")

st.success(
    f"{drink_number}번을 선택하면 → {vending_machine[drink_number]}"
)


st.write(
    "다른 번호도 여러 번 선택해 보세요."
)


st.info(
    "💭 번호를 바꾸어 보면서 입력과 출력 사이에서 "
    "발견한 내용을 활동지의 [탐구1]에 적어 보세요."
)


# =========================================================
# 탐구 2
# =========================================================

st.divider()

st.header("탐구 2. 여러 관계를 비교해 보세요")

st.write(
    "세 가지 상황을 모두 살펴보세요. "
    "x의 값을 직접 바꾸면서 y가 어떻게 정해지는지 관찰해 봅시다."
)


situation = st.radio(
    "탐구할 상황을 선택하세요.",
    [
        "① 학생 번호와 키",
        "② 자연수와 그 수의 약수",
        "③ 과자 개수와 전체 무게"
    ],
    horizontal=True,
    key="situation"
)


# =========================================================
# 상황 1
# =========================================================

if situation == "① 학생 번호와 키":

    st.subheader("상황 ① 학생 번호와 키")

    st.write(
        "어느 학급 학생 5명의 번호와 키를 조사했습니다."
    )

    height_data = {
        1: 153,
        2: 161,
        3: 158,
        4: 166,
        5: 155
    }


    student_number = st.select_slider(
        "학생 번호 x",
        options=[1, 2, 3, 4, 5],
        value=1,
        key="student_number"
    )


    height = height_data[student_number]


    col1, col2 = st.columns(2)


    with col1:

        st.metric(
            "입력 x",
            student_number
        )


    with col2:

        st.metric(
            "출력 y",
            f"{height} cm"
        )


    st.success(
        f"x = {student_number}일 때 → y = {height}"
    )


    st.write(
        "학생 번호를 여러 번 바꾸어 보세요."
    )


# =========================================================
# 상황 2
# =========================================================

elif situation == "② 자연수와 그 수의 약수":

    st.subheader("상황 ② 자연수와 그 수의 약수")

    st.write(
        "자연수 x를 하나 선택하면 "
        "그 수의 약수들을 y라고 합니다."
    )


    number = st.slider(
        "자연수 x",
        min_value=1,
        max_value=12,
        value=6,
        step=1,
        key="divisor_number"
    )


    divisors = []

    for i in range(1, number + 1):

        if number % i == 0:

            divisors.append(i)


    col1, col2 = st.columns(2)


    with col1:

        st.metric(
            "입력 x",
            number
        )


    with col2:

        st.markdown("### 출력 y")

        st.write(
            ", ".join(
                str(value)
                for value in divisors
            )
        )


    st.success(
        f"x = {number}일 때 → "
        f"y = {', '.join(str(value) for value in divisors)}"
    )


    st.write(
        "x를 여러 값으로 바꾸면서 "
        "하나의 x에 y가 몇 개 나타나는지 살펴보세요."
    )


# =========================================================
# 상황 3
# =========================================================

else:

    st.subheader("상황 ③ 과자 개수와 전체 무게")

    st.write(
        "과자 한 개의 무게가 5 g입니다."
    )


    snack_number = st.slider(
        "과자의 개수 x",
        min_value=1,
        max_value=10,
        value=4,
        step=1,
        key="snack_number"
    )


    total_weight = snack_number * 5


    col1, col2 = st.columns(2)


    with col1:

        st.metric(
            "입력 x",
            f"{snack_number}개"
        )


    with col2:

        st.metric(
            "출력 y",
            f"{total_weight} g"
        )


    st.success(
        f"x = {snack_number}일 때 → "
        f"y = {total_weight}"
    )


    st.write(
        "과자의 개수를 여러 값으로 바꾸어 보세요."
    )


# =========================================================
# 탐구 2 공통 안내
# =========================================================

st.info(
    "💭 세 가지 상황을 모두 살펴본 뒤, "
    "서로 비슷한 점과 다른 점을 활동지의 [탐구2]에 정리해 보세요."
)


# =========================================================
# 웹 앱 마무리
# =========================================================

st.divider()

st.header("✏️ 이제 활동지로 돌아갑시다")

st.write(
    "웹 앱에서 여러 관계를 충분히 관찰했다면, "
    "이제 활동지의 [탐구3]에서 지금까지 발견한 내용을 정리해 보세요."
)


st.markdown(
    """
### 생각해 볼 것

- 어떤 관계들은 서로 어떤 공통점이 있었나요?
- 다른 관계에서는 무엇이 달랐나요?
- 여러분의 말로 '함수'를 설명한다면 어떻게 표현할 수 있을까요?
"""
)


st.warning(
    "아직 교과서의 정의를 먼저 보지 말고, "
    "웹 앱에서 관찰한 내용을 바탕으로 자신의 생각을 먼저 적어 보세요."
)


st.caption(
    "※ 웹 앱의 역할은 여기까지입니다. "
    "이후 정리는 활동지와 모둠 토의에서 이어갑니다."
)