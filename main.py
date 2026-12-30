
import random
from decimal import Decimal, ROUND_HALF_UP

import streamlit as st
import streamlit.components.v1 as components


# =====================================
# ページ設定
# =====================================
st.set_page_config(
    page_title="ふたりの折半ルーレット",
    page_icon="🎰",
    layout="centered"
)


# =====================================
# デザイン
# =====================================
st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: 30px;
        font-weight: bold;
        margin-bottom: 5px;
    }

    .sub-title {
        text-align: center;
        color: gray;
        margin-bottom: 25px;
    }

    .result-box {
        background-color: rgba(120, 120, 120, 0.10);
        padding: 20px;
        border-radius: 15px;
        margin-top: 15px;
    }

    .amount {
        font-size: 28px;
        font-weight: bold;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)


# =====================================
# セッション状態
# =====================================
if "result" not in st.session_state:
    st.session_state.result = None


# =====================================
# タイトル
# =====================================
st.markdown(
    '<div class="main-title">🎰 ふたりの折半ルーレット</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">今日のお会計、運に任せてみよう！</div>',
    unsafe_allow_html=True
)

st.divider()


# =====================================
# 食事代入力
# =====================================
st.subheader("💰 食事代の入力")

col1, col2 = st.columns(2)

with col1:
    amount_a = st.number_input(
        "Aさんの食事代（円）",
        min_value=0,
        max_value=10000000,
        value=1000,
        step=100
    )

with col2:
    amount_b = st.number_input(
        "Bさんの食事代（円）",
        min_value=0,
        max_value=10000000,
        value=3000,
        step=100
    )


# =====================================
# 前回の結果と入力金額を比較
# =====================================
result = st.session_state.result

if result is not None:
    if (
        result["amount_a"] != amount_a
        or result["amount_b"] != amount_b
    ):
        st.session_state.result = None


# =====================================
# 差額計算
# =====================================
difference = abs(amount_a - amount_b)

st.markdown(
    f"""
    <div class="result-box">
        <p style="text-align:center;">
            2人の食事代の差額
        </p>
        <div class="amount">
            ¥{difference:,}
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# =====================================
# 追加負担する人
# =====================================
st.subheader("👤 今回多く支払う人")

payer = st.radio(
    "追加負担する人を選択してください",
    ["Aさん", "Bさん"],
    horizontal=True
)

st.caption(
    "選択した人が相手の食事代の一部を追加で負担します。"
)

st.divider()


# =====================================
# ルーレット設定
# =====================================
rates = [0, 10, 20, 30]

# 追加負担の軽減率
REDUCTION_RATE = Decimal("0.25")


# =====================================
# ルーレット作成
# =====================================
def create_roulette(selected_rate=None, spin_id=0):

    colors = [
        "#F4B942",
        "#EA6B6B",
        "#4B9FE1",
        "#66BB8A"
    ]

    segments = ", ".join(
        f"{colors[i]} {i * 90}deg {(i + 1) * 90}deg"
        for i in range(4)
    )

    labels = ""

    positions = [
        ("75%", "25%"),
        ("75%", "75%"),
        ("25%", "75%"),
        ("25%", "25%")
    ]

    for i, rate in enumerate(rates):
        x, y = positions[i]

        labels += f"""
        <div class="label"
             style="left:{x}; top:{y};">
            {rate}%
        </div>
        """

    # 抽選結果に応じた回転角度
    if selected_rate is not None:

        index = rates.index(selected_rate)

        target_angle = (
            360 - (index * 90 + 45)
        ) % 360

        final_angle = 360 * 8 + target_angle

        animation = f"""
        <style>
            @keyframes spin{spin_id} {{
                from {{
                    transform: rotate(0deg);
                }}
                to {{
                    transform: rotate({final_angle}deg);
                }}
            }}

            .wheel {{
                animation: spin{spin_id} 4s
                    cubic-bezier(0.12, 0.75, 0.15, 1)
                    forwards;
            }}
        </style>
        """

    else:
        animation = ""

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <style>

        body {{
            margin: 0;
            background: transparent;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 330px;
            overflow: hidden;
        }}

        .container {{
            position: relative;
            width: 290px;
            height: 290px;
        }}

        .wheel {{
            width: 290px;
            height: 290px;
            border-radius: 50%;
            background: conic-gradient({segments});
            border: 7px solid #444;
            box-sizing: border-box;
            position: relative;
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }}

        .label {{
            position: absolute;
            transform: translate(-50%, -50%);
            font-size: 23px;
            font-weight: bold;
            color: white;
            text-shadow: 1px 2px 3px rgba(0,0,0,0.5);
            z-index: 2;
        }}

        .pointer {{
            position: absolute;
            top: -9px;
            left: 50%;
            transform: translateX(-50%);
            z-index: 5;
            width: 0;
            height: 0;
            border-left: 17px solid transparent;
            border-right: 17px solid transparent;
            border-top: 30px solid #333;
        }}

        .center {{
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            width: 35px;
            height: 35px;
            background: white;
            border: 4px solid #444;
            border-radius: 50%;
            z-index: 3;
        }}

    </style>

    {animation}

    </head>

    <body>

        <div class="container">

            <div class="pointer"></div>

            <div class="wheel">
                {labels}
                <div class="center"></div>
            </div>

        </div>

    </body>
    </html>
    """

    components.html(html, height=330)


# =====================================
# ルーレット表示
# =====================================
st.subheader("🎡 ルーレット")

if st.session_state.result is None:

    create_roulette()

else:

    create_roulette(
        st.session_state.result["rate"],
        st.session_state.result["spin_id"]
    )


# =====================================
# 抽選ボタン
# =====================================
if st.button(
    "🎰 ルーレットを回す！",
    use_container_width=True,
    type="primary"
):

    # 4種類から均等確率で抽選
    selected_rate = random.choice(rates)

    # =================================
    # 追加負担額の計算
    # =================================

    # 差額 × 抽選割合 × 軽減率25%
    raw_extra = (
        Decimal(difference)
        * Decimal(selected_rate)
        / Decimal(100)
        * REDUCTION_RATE
    )

    # 1円未満は四捨五入
    extra = int(
        raw_extra.quantize(
            Decimal("1"),
            rounding=ROUND_HALF_UP
        )
    )

    # =================================
    # 支払い金額の計算
    # =================================

    # 相手の支払い金額を超えないよう調整
    if payer == "Aさん":

        extra = min(extra, amount_b)

        final_a = amount_a + extra
        final_b = amount_b - extra

    else:

        extra = min(extra, amount_a)

        final_a = amount_a - extra
        final_b = amount_b + extra

    # =================================
    # 抽選結果を保存
    # =================================

    previous_id = (
        st.session_state.result["spin_id"]
        if st.session_state.result is not None
        else 0
    )

    st.session_state.result = {
        "rate": selected_rate,
        "extra": extra,
        "payer": payer,
        "amount_a": amount_a,
        "amount_b": amount_b,
        "difference": difference,
        "final_a": final_a,
        "final_b": final_b,
        "spin_id": previous_id + 1
    }

    st.rerun()


# =====================================
# 抽選結果表示
# =====================================
if st.session_state.result is not None:

    result = st.session_state.result

    st.divider()

    st.subheader("🎉 抽選結果")

    st.markdown(
        f"""
        <div class="result-box">

            <p style="text-align:center;">
                今回の抽選結果
            </p>

            <div class="amount">
                {result["rate"]}%
            </div>

            <p style="text-align:center;">
                {result["payer"]}が多く支払います！
            </p>

            <div class="amount">
                +¥{result["extra"]:,}
            </div>

            <p style="text-align:center;">
                追加負担額
            </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    # =================================
    # 最終支払い金額
    # =================================

    st.subheader("💳 最終的な支払い金額")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Aさん",
            f"¥{result['final_a']:,}",
            delta=f"{result['final_a'] - result['amount_a']:+,}円"
        )

    with col2:

        st.metric(
            "Bさん",
            f"¥{result['final_b']:,}",
            delta=f"{result['final_b'] - result['amount_b']:+,}円"
        )

    st.success(
        f"2人の支払い合計：¥{result['final_a'] + result['final_b']:,}"
    )

    st.caption(
        "※支払い金額が0円未満にならないように調整しています。"
    )

    # =================================
    # リセット
    # =================================

    if st.button(
        "結果をリセット",
        use_container_width=True
    ):

        st.session_state.result = None
        st.rerun()
