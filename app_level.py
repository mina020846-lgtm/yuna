import streamlit as st

st.set_page_config(page_title="教材與詞彙等級比對查詢器")
st.title("教材與詞彙等級比對查詢器")
st.write("輸入詞彙或貼上短句，快速查看內建參考等級，並可連至國教院官方基準查詢。")

st.markdown("[前往國家教育研究院「臺灣華語文能力基準」官方網站](https://coct.naer.edu.tw/)")

vocab_levels = {
    "你好": "入門級",
    "謝謝": "入門級",
    "喜歡": "基礎級",
    "吃飯": "基礎級",
    "猶豫": "進階級",
    "習慣": "進階級",
    "忍不住": "進階級",
    "雖然": "基礎級",
    "但是": "基礎級",
    "反而": "高階級",
    "甚至": "高階級",
}

user_input = st.text_input("請輸入要查詢的詞彙（多個詞可用逗號或空白分開，例如：你好, 猶豫, 反而）", "你好, 猶豫, 反而")

if st.button("開始比對"):
    raw_items = [x.strip() for x in user_input.replace("，", ",").replace(" ", ",").split(",") if x.strip()]
    if not raw_items:
        st.warning("請先輸入至少一個詞彙。")
    else:
        for word in raw_items:
            level = vocab_levels.get(word, "未收錄於範例清單（可點上方國教院連結查詢）")
            st.write(f"**{word}** → {level}")
