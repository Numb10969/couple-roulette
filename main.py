
import streamlit as st
import streamlit.components.v1 as components
import random
import time

from decimal import Decimal, ROUND_HALF_UP


# ==========================================
# 基本設定
# ==========================================

st.set_page_config(
    page_title="ふたりの折半ルーレット",
    page_icon="🎰",
    layout="centered"
)

# ルーレットの抽選候補
RATES = [0, 10, 20, 30]

# 回転時間
SPIN_DURATION = 8


# ==========================================
# セッション状態の初期化
# ==========================================

if "result" not in st.session_state:
    st.session_state.result = None

if "spin_id" not in st.session_state:
    st.session_state.spin_id = 0


# ==========================================
# CSSデザイン
# ==========================================

st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: 30px;
        font-weight: bold;
        margin-bottom: 10px;
    }

    .sub-title {
        text-align: center;
        color: gray;
        margin-bottom: 25px;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# ルーレット作成関数
# ==========================================

def create_roulette(selected_rate=None, spin_id=0, animate=True):

    colors = [
        "#F4B942",
        "#EA6B6B",
        "#4B9FE1",
        "#66BB8A"
    ]

    segments = ", ".join([
        f"{colors[i]} {i * 25}% {(i + 1) * 25}%"
        for i in range(4)
    ])

    labels = """
        <div class="label" style="top: 25%; left: 75%;">0%</div>
        <div class="label" style="top: 75%; left: 75%;">10%</div>
        <div class="label" style="top: 75%; left: 25%;">20%</div>
        <div class="label" style="top: 25%; left: 25%;">30%</div>
    """

    animation = ""

    # 抽選結果に応じた回転角度
    if selected_rate is not None:

        index = RATES.index(selected_rate)

        target_angle = (
            360 - (index * 90 + 45)
        ) % 360

        final_angle = 360 * 8 + target_angle

        if animate:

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
                    animation: spin{spin_id} {SPIN_DURATION}s cubic-bezier(0.15, 0.8, 0.15, 1) forwards;
                }}
            </style>
            """

        else:

            animation = f"""
            <style>
                .wheel {{
                    transform: rotate({final_angle}deg);
                }}
            </style>
            """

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


# ==========================================
# タイトル
# ==========================================

st.markdown(
    '<div class="main-title">🎰 ふたりの折半ルーレット</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">今日の食事代、どちらが多く払う？</div>',
    unsafe_allow_html=True
)


# ==========================================
# 食事代の入力
# ==========================================

st.subheader("💰 食事代を入力")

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


# ==========================================
# 差額の計算
# ==========================================

difference = abs(amount_a - amount_b)

total_amount = amount_a + amount_b

st.divider()

st.metric(
    "食事代の差額",
    f"¥{difference:,}"
)


# ==========================================
# 多く支払う人の選択
# ==========================================

st.subheader("👤 追加負担する人")

payer = st.radio(
    "どちらが多く支払いますか？",
    ["Aさん", "Bさん"],
    horizontal=True
)


# ==========================================
# 軽減率の計算
# ==========================================

if total_amount > 0:

    reduction_rate = (
        Decimal("0.50")
        + Decimal("0.50")
        * Decimal(difference)
        / Decimal(total_amount)
    )

else:

    reduction_rate = Decimal("0.50")


# ==========================================
# ルーレット表示
# ==========================================

st.divider()

st.subheader("🎰 ルーレット")

result = st.session_state.result

if result is None:

    create_roulette()

elif result["animation_done"]:

    create_roulette(
        selected_rate=result["rate"],
        spin_id=result["spin_id"],
        animate=False
    )

else:

    create_roulette(
        selected_rate=result["rate"],
        spin_id=result["spin_id"],
        animate=True
    )

    st.info("🎲 抽選中です……")

    # ルーレットが止まるまで待機
    time.sleep(SPIN_DURATION + 0.3)

    st.session_state.result["animation_done"] = True

    result = st.session_state.result


# ==========================================
# 抽選ボタン
# ==========================================

if st.button(
    "🎲 ルーレットを回す！",
    use_container_width=True
):

    # 抽選
    selected_rate = random.choice(RATES)

    # ======================================
    # 追加負担額の計算
    # ======================================

    raw_extra = (
        Decimal(total_amount)
        * Decimal(selected_rate)
        / Decimal(100)
        * (Decimal("1") - reduction_rate)
    )

    extra = int(
        raw_extra.quantize(
            Decimal("1"),
            rounding=ROUND_HALF_UP
        )
    )

    # ======================================
    # 支払い金額の計算
    # ======================================

    if payer == "Aさん":

        extra = min(extra, amount_b)

        final_a = amount_a + extra
        final_b = amount_b - extra

    else:

        extra = min(extra, amount_a)

        final_a = amount_a - extra
        final_b = amount_b + extra

    # ======================================
    # 抽選結果を保存
    # ======================================

    st.session_state.spin_id += 1

    st.session_state.result = {
        "rate": selected_rate,
        "extra": extra,
        "payer": payer,
        "amount_a": amount_a,
        "amount_b": amount_b,
        "difference": difference,
        "total_amount": total_amount,
        "reduction_rate": float(reduction_rate),
        "final_a": final_a,
        "final_b": final_b,
        "spin_id": st.session_state.spin_id,
        "animation_done": False
    }

    st.rerun()


# ==========================================
# 抽選結果の表示
# ==========================================

result = st.session_state.result

if result is not None and result["animation_done"]:

    st.divider()

    st.subheader("🎉 今回の抽選結果")

    st.title(f'{result["rate"]}%')

    st.success(
        f'{result["payer"]}が多く支払います！'
    )

    st.metric(
        "追加負担額",
        f'+¥{result["extra"]:,}'
    )

    # ======================================
    # 最終的な支払い金額
    # ======================================

    st.subheader("💳 最終的な支払い金額")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Aさん",
            f'¥{result["final_a"]:,}',
            delta=f'{result["final_a"] - result["amount_a"]:+,}円'
        )

    with col2:

        st.metric(
            "Bさん",
            f'¥{result["final_b"]:,}',
            delta=f'{result["final_b"] - result["amount_b"]:+,}円'
        )

    st.success(
        f'2人の支払い合計：¥{result["final_a"] + result["final_b"]:,}'
    )

    # ======================================
    # 計算内容
    # ======================================

    with st.expander("計算の詳細を見る"):

        st.write(
            f'食事代の合計：¥{result["total_amount"]:,}'
        )

        st.write(
            f'食事代の差額：¥{result["difference"]:,}'
        )

        st.write(
            f'ルーレットの割合：{result["rate"]}%'
        )

        st.write(
            f'軽減率：{result["reduction_rate"] * 100:.1f}%'
        )

        st.write(
            f'追加負担額：¥{result["extra"]:,}'
        )

    st.caption(
        "※追加負担額は1円単位で四捨五入しています。"
        "支払い金額がマイナスにならないよう調整しています。"
    )

    # ======================================
    # リセットボタン
    # ======================================

    if st.button(
        "🔄 結果をリセット",
        use_container_width=True
    ):

        st.session_state.result = None
        st.rerun()
