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
# 일반 자판기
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


st.write("다른 번호도 여러 번 선택해 보세요.")


with st.expander("전체 자판기 확인하기"):

    st.table(
        [
            {
                "입력": "1번",
                "출력": "콜라"
            },
            {
                "입력": "2번",
                "출력": "오렌지주스"
            },
            {
                "입력": "3번",
                "출력": "생수"
            },
            {
                "입력": "4번",
                "출력": "우유"
            },
            {
                "입력": "5번",
                "출력": "레몬에이드"
            }
        ]
    )


st.info(
    "💭 번호를 바꾸어 보면서 입력과 출력 사이에서 "
    "발견한 내용을 활동지에 적어 보세요."
)


# =========================================================
# 탐구 2
# =========================================================

st.divider()

st.header("탐구 2. 이것도 같은 관계일까?")

st.write(
    "이번에는 여러 가지 상황을 살펴봅시다. "
    "x의 값을 직접 바꾸면서 y가 어떻게 정해지는지 확인해 보세요."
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
        f"x = {student_number}을 선택하면 "
        f"y = {height}가 정해집니다."
    )


    st.write(
        "다른 학생 번호도 선택해 보면서 결과를 비교해 보세요."
    )


    correct_answer = "함수이다"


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

        st.write("**나오는 y의 값**")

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
        "x를 여러 값으로 바꾸어 보면서 "
        "하나의 x에 y가 몇 개 나타나는지 살펴보세요."
    )


    correct_answer = "함수가 아니다"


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
        "과자의 개수를 바꾸면서 "
        "전체 무게가 어떻게 정해지는지 확인해 보세요."
    )


    correct_answer = "함수이다"


# =========================================================
# 학생 판단
# =========================================================

st.subheader("🤔 여러분의 판단")

student_answer = st.radio(
    "이 관계에서 y는 x에 대한 함수일까요?",
    [
        "함수이다",
        "함수가 아니다"
    ],
    horizontal=True,
    index=None,
    key=f"answer_{situation}"
)


if st.button(
    "내 생각 확인하기",
    key=f"check_{situation}"
):

    if student_answer is None:

        st.warning(
            "먼저 자신의 생각을 선택해 보세요."
        )

    elif student_answer == correct_answer:

        st.success(
            "🎉 맞았습니다!"
        )

        if correct_answer == "함수이다":

            st.write(
                "x의 값을 하나 정했을 때 "
                "그에 대응하는 y의 값이 하나씩 정해집니다."
            )

        else:

            st.write(
                "x의 값을 하나 정했을 때 "
                "y의 값이 하나로 정해지지 않는 경우가 있습니다."
            )

    else:

        st.error(
            "다시 한번 x의 값을 여러 번 바꾸어 관찰해 보세요."
        )


st.info(
    "💭 세 상황을 모두 탐구한 뒤, "
    "'함수'가 되는 관계의 공통점을 활동지에 적어 보세요."
)


# =========================================================
# 함수의 뜻 확인
# =========================================================

st.divider()

st.header("지금까지 발견한 내용을 정리해 봅시다")


st.write(
    "지금까지 여러 관계를 탐구했습니다."
)

st.write(
    "여러분이 생각하는 **함수**란 어떤 관계인지 "
    "먼저 활동지에 한 문장으로 적어 보세요."
)


with st.expander("교과서의 표현 확인하기"):

    st.success(
        "두 변수 x, y에 대하여 "
        "x의 값이 변함에 따라 y의 값이 하나씩 정해지는 "
        "두 양 사이의 대응 관계가 있을 때, "
        "y를 x에 대한 함수라고 합니다."
    )


# =========================================================
# 탐구 3
# =========================================================

st.divider()

st.header("탐구 3. 함수 기계")

st.write(
    "이번에는 입력한 x의 값에 따라 "
    "어떤 값이 나오는지 살펴봅시다."
)


st.subheader("함수 기계")

st.latex(r"f(x)=2x")


x_value = st.slider(
    "기계에 넣을 x의 값을 선택하세요.",
    min_value=-5,
    max_value=10,
    value=3,
    step=1,
    key="function_machine_x"
)


fx_value = 2 * x_value


# ---------------------------------------------------------
# 입력 → 함수 → 출력
# ---------------------------------------------------------

col1, col2, col3 = st.columns([1, 1, 1])


with col1:

    st.markdown("### 입력")

    st.metric(
        "x",
        x_value
    )


with col2:

    st.markdown("### 함수 기계")

    st.latex(r"f(x)=2x")


with col3:

    st.markdown("### 출력")

    st.metric(
        "f(x)",
        fx_value
    )


st.write("")


st.success(
    f"x = {x_value}을 넣으면 "
    f"f({x_value}) = {fx_value}가 나옵니다."
)


st.latex(
    rf"f({x_value})"
    rf"=2\times({x_value})"
    rf"={fx_value}"
)


st.info(
    f"💭 f({x_value})는 무엇을 의미하는지 "
    "자신의 말로 설명해 보세요."
)


# =========================================================
# 함숫값 연습
# =========================================================

st.subheader("직접 확인해 보기")


practice_x = st.number_input(
    "f(x)=2x에서 알고 싶은 x의 값을 입력하세요.",
    min_value=-100,
    max_value=100,
    value=5,
    step=1,
    key="practice_x"
)


if st.button(
    "함숫값 확인",
    key="practice_button"
):

    practice_y = 2 * practice_x

    st.write(
        f"x = {practice_x}일 때"
    )

    st.latex(
        rf"f({practice_x})"
        rf"=2\times({practice_x})"
        rf"={practice_y}"
    )


# =========================================================
# 미니 도전
# =========================================================

st.divider()

st.header("🎯 미니 도전")

st.write(
    "다음 상황을 보고 함수인지 생각해 보세요."
)


challenge = st.selectbox(
    "문제를 선택하세요.",
    [
        "문제 1",
        "문제 2",
        "문제 3"
    ],
    key="challenge"
)


if challenge == "문제 1":

    st.write(
        "🍦 한 개에 1600원인 아이스크림을 "
        "x개 살 때 지불하는 금액을 y원이라고 합니다."
    )

    challenge_answer = "함수이다"


elif challenge == "문제 2":

    st.write(
        "▭ 둘레의 길이가 x cm인 직사각형의 "
        "넓이를 y cm²라고 합니다."
    )

    challenge_answer = "함수가 아니다"


else:

    st.write(
        "🔢 자연수 x보다 작은 홀수의 개수를 "
        "y라고 합니다."
    )

    challenge_answer = "함수이다"


challenge_choice = st.radio(
    "y는 x에 대한 함수일까요?",
    [
        "함수이다",
        "함수가 아니다"
    ],
    horizontal=True,
    index=None,
    key=f"challenge_choice_{challenge}"
)


if st.button(
    "도전 결과 확인",
    key=f"challenge_button_{challenge}"
):

    if challenge_choice is None:

        st.warning(
            "먼저 자신의 생각을 선택하세요."
        )

    elif challenge_choice == challenge_answer:

        st.success(
            "🎉 맞았습니다!"
        )

    else:

        st.error(
            "x 하나를 정했을 때 y가 몇 개 정해지는지 "
            "다시 생각해 보세요."
        )


# =========================================================
# 수업 마무리
# =========================================================

st.divider()

st.header("오늘의 발견")

st.write(
    "오늘 웹 앱에서 발견한 내용을 바탕으로 "
    "활동지의 문장을 완성해 보세요."
)


st.markdown(
    """
### 함수란?

**x의 값이 정해지면 ________________________________________________.**
"""
)


st.markdown(
    """
### 함숫값이란?

**함수 y=f(x)에서 x의 값이 정해졌을 때 ________________________________.**
"""
)


st.caption(
    "※ 웹 앱에서는 여러 관계를 직접 탐구하고, "
    "수학적인 정의와 설명은 활동지에서 정리해 보세요."
)