import streamlit as st

# 1. ページ設定
st.set_page_config(page_title="Okinawa MaaS Prototype", layout="centered")

st.title("🌴 Okinawa Tourist MaaS Prototype")

# 2. 検索入力エリア
st.subheader("📍 ルート検索")
col1, col2 = st.columns(2)
with col1:
    start = st.selectbox("出発地", ["那覇空港", "国際通り"])
with col2:
    # 目的地によって値段が変わるように辞書を定義（デモ用）
    dest_options = {
        "沖縄美ら海水族館": {"time": "2時間30分", "bus_fare": 2500, "taxi_fare": 15000},
        "首里城公園": {"time": "40分", "bus_fare": 240, "taxi_fare": 1800},
        "アメリカンビレッジ": {"time": "50分", "bus_fare": 800, "taxi_fare": 4000}
    }
    goal = st.selectbox("目的地", list(dest_options.keys()))

# 選択された目的地のデータを取得
selected_data = dest_options[goal]

# 3. 状態管理（検索フラグなど）
if "searched" not in st.session_state:
    st.session_state.searched = False
if "sub_applied" not in st.session_state:
    st.session_state.sub_applied = False

# 検索ボタン
if st.button("🔍 このルートで検索"):
    st.session_state.searched = True
    st.session_state.sub_applied = False # 検索し直した時はサブスク解除

# --- 4. 検索後の表示エリア ---
if st.session_state.searched:
    st.divider()
    st.success(f"【検索結果】 {start} ➔ {goal}")
    
    col_a, col_b = st.columns(2)
    
    # --- 公共交通エリア ---
    with col_a:
        st.info("🚌 公共交通（バス・モノレール）")
        st.metric("所要時間", f"約{selected_data['time']}")
        # サブスク適用中なら価格表示を変える
        if st.session_state.sub_applied:
            st.metric("概算運賃", "0円", delta="-100% (MaaS適用)", delta_color="inverse")
        else:
            st.metric("概算運賃", f"{selected_data['bus_fare']:,}円")
            
        st.link_button("バス予約・時刻表を確認", "https://www.bus-navi.okinawa/") 
        
    # --- タクシーエリア ---
    with col_b:
        st.warning("🚕 タクシー")
        st.metric("所要時間", "（バスより少し早い）") # 簡易表示
        
        # サブスク適用中なら割引表示
        if st.session_state.sub_applied:
            discounted_taxi = int(selected_data['taxi_fare'] * 0.9)
            st.metric("概算運賃", f"{discounted_taxi:,}円", delta="-10% (クーポン適用)")
        else:
            st.metric("概算運賃", f"{selected_data['taxi_fare']:,}円")
            
        st.link_button("タクシー配車サイトへ", "https://www.taxi-tokyo.or.jp/taxi/app.html")

    # --- 5. サブスク体験エリア ---
    st.divider()
    
    # まだサブスク適用していない場合のみボタンを表示
    if not st.session_state.sub_applied:
        st.subheader("🎁 MaaS限定パッケージ")
        st.write("フィンランドのWhimをモデルとした定額制プランです。")
        if st.button("MaaSサブスク（沖縄周遊パス）を適用する"):
            st.session_state.sub_applied = True
            st.rerun() # 画面を再読み込みして価格を更新

    # サブスク適用後のメッセージ
    else:
        st.balloons() # 演出
        st.write("### ✅ サブスク適用済み")
        st.success("MaaSパス適用中：バス運賃が無料になり、タクシーが割引されています！")
        if st.button("サブスクを解除して再検索"):
            st.session_state.sub_applied = False
            st.rerun()
