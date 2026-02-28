import streamlit as st
from dotenv import load_dotenv
import os

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

# .env を読み込む
load_dotenv()

st.set_page_config(page_title="Streamlit LLM App", page_icon="🤖")

st.title("🤖 LLM相談アプリ")
st.write("""
このアプリは、入力した文章をもとにLLMが回答します。  
ラジオボタンで「どんな専門家として回答するか」を選べます。
""")

# --- 専門家選択（要件：ラジオボタン） ---
expert = st.radio(
    "専門家を選んでください",
    ["キャリアコーチ", "健康アドバイザー"]
)

user_text = st.text_input("相談内容を入力してください（例：転職活動の進め方を教えて）")

def ask_llm(user_text: str, expert: str) -> str:
    if expert == "キャリアコーチ":
        system_text = "あなたはキャリアコーチです。具体的で現実的な助言をしてください。"
    else:
        system_text = "あなたは健康アドバイザーです。安全に配慮し、一般的な助言をしてください。"

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    messages = [
        SystemMessage(content=system_text),
        HumanMessage(content=user_text),
    ]

    result = llm.invoke(messages)   
    return result.content

if st.button("送信"):
    if not user_text.strip():
        st.warning("相談内容を入力してください。")
    else:
        with st.spinner("LLMが考え中..."):
            answer = ask_llm(user_text, expert)

        st.subheader("回答")
        st.write(answer)