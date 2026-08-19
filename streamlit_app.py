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
    "여러 가지 값을 직접 바꾸어 보면서 "
    "입력과 출력 사이의 관계를 자유롭게 탐구해 보세요."
)

st.info(
    "💡 값을 여러 번 바꾸어 보세요. "
    "어떤 일이 일어나는지 천천히 관찰해 봅시다."
)


# =========================================================
# 탐구 1
# =========================================================

st.divider()

st.header("탐구 1. 하나를 선택해 보세요")

st.write(
    "자판기의 번호를 하나 선택해 보세요."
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
    f"{drink_number}번 → {vending_machine[drink_number]}"
)


# =========================================================
# 탐구 2
# =========================================================

st.divider()

st.header("탐구 2. 여러 관계를 살펴보세요")

st.write(
    "세 가지 상황을 자유롭게 선택하고 "
    "x의 값을 여러 번 바꾸어 보세요."
)


situation = st.radio(
    "상황 선택",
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

    st.subheader("① 학생 번호와 키")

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
            "x",
            student_number
        )


    with col2:

        st.metric(
            "y",
            f"{height} cm"
        )


    st.success(
        f"x = {student_number}  →  y = {height}"
    )


# =========================================================
# 상황 2
# =========================================================

elif situation == "② 자연수와 그 수의 약수":

    st.subheader("② 자연수와 그 수의 약수")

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
            "x",
            number
        )


    with col2:

        st.markdown("### y")

        st.write(
            ", ".join(
                str(value)
                for value in divisors
            )
        )


    st.success(
        f"x = {number}  →  "
        f"y = {', '.join(str(value) for value in divisors)}"
    )


# =========================================================
# 상황 3
# =========================================================

else:

    st.subheader("③ 과자 개수와 전체 무게")

    st.write(
        "과자 한 개의 무게는 5 g입니다."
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
            "x",
            f"{snack_number}개"
        )


    with col2:

        st.metric(
            "y",
            f"{total_weight} g"
        )


    st.success(
        f"x = {snack_number}  →  y = {total_weight}"
    )


# =========================================================
# 자유 탐구 안내
# =========================================================

st.divider()

st.subheader("🔎 더 살펴보기")

st.write(
    "앞의 상황들을 다시 선택하면서 "
    "x와 y 사이의 관계를 자유롭게 비교해 보세요."
)