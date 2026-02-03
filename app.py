import streamlit as st

st.set_page_config(page_title="Okinawa MaaS Prototype", layout="centered")

st.title("Okinawa Tourist MaaS Prototype")

# 1. 検索入力エリア
st.subheader("📍 ルート検索")
col1, col2 = st.columns(2)
with col1:
    start = st.selectbox("出発地", ["那覇空港"])
with col2:
    goal = st.selectbox("目的地", ["沖縄美ら海水族館", "首里城公園", "アメリカンビレッジ"])

# 検索フラグの管理
if "searched" not in st.session_state:
    st.session_state.searched = False
if "sub_applied" not in st.session_state:
    st.session_state.sub_applied = False

# 検索ボタン
if st.button("このルートで検索"):
    st.session_state.searched = True
    st.session_state.sub_applied = False # 検索し直した時はサブスク解除

# --- 2. 検索後の表示エリア ---
if st.session_state.searched:
    st.divider()
    st.success(f"【検索結果】 {start} ➔ {goal}")
    
    col_a, col_b = st.columns(2)
    
    # --- 公共交通エリア ---
    with col_a:
        st.info("🚌 公共交通（バス・モノレール）")
        st.metric("所要時間", "約2時間30分")
        st.metric("概算運賃", "3,000円")
        # 🔗 リンク連携機能を追加
        st.link_button("バス予約・時刻表を確認", "https://www.bus-navi.okinawa/") 
        
    # --- タクシーエリア ---
    with col_b:
        st.warning("🚕 タクシー")
        st.metric("所要時間", "約1時間40分")
        st.metric("概算運賃", "15,000円")
        # 🔗 リンク連携機能を追加（例として代表的な配車アプリ等の案内）
        st.link_button("タクシー配車サイトへ", "https://www.taxi-tokyo.or.jp/taxi/app.html")

    # --- 3. サブスク体験エリア ---
    st.divider()
    st.subheader("🎁 MaaS限定パッケージ")
    st.write("フィンランドのWhimをモデルとした定額制プランです。")
    
    if st.button("MaaSサブスク（沖縄周遊パス）を適用する"):
        st.session_state.sub_applied = True

    # --- サブスク適用後の結果表示 ---
    if st.session_state.sub_applied:
        st.balloons() # 演出
        st.write("### ✅ サブスク適用後のコスト")
        st.success("今回の移動費用：実質 0円")
        st.info("※「3日間 5,000円の沖縄路線バス周遊パス」に含まれるため、今回のバス運賃はかかりません。")
        st.write("さらに、タクシー利用も10%割引クーポンが適用されます。")
