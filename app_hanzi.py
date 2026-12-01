import streamlit as st

st.set_page_config(page_title="漢字易混字辨析出題器")
st.title("漢字易混字辨析出題器")
st.write("針對 L2 學習者容易搞混的字，快速產生選字填空練習題，並可一鍵下載練習單。")

char_a = st.text_input("易混字 A", "買")
char_b = st.text_input("易混字 B", "賣")
sentence_a = st.text_input("包含「字 A」的例句（用底線代表空格）", "我昨天去超商____了一杯咖啡。")
sentence_b = st.text_input("包含「字 B」的例句（用底線代表空格）", "老闆正在____水果，生意很好。")

if st.button("生成辨析練習題"):
    worksheet = (
        f"【漢字辨析練習單】請填入「{char_a}」或「{char_b}」\n\n"
        f"1. {sentence_a}\n"
        f"2. {sentence_b}\n\n"
        f"【參考答案】\n"
        f"1. {char_a}\n"
        f"2. {char_b}\n"
    )
    st.subheader("產出的練習題預覽")
    st.code(worksheet, language="text")

    st.download_button(
        label="下載練習單（.txt）",
        data=worksheet,
        file_name="hanzi_practice.txt",
        mime="text/plain",
    )
