import os

import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None

st.set_page_config(page_title="AI留学アドバイザー", page_icon="🎓")

st.title("🎓 AI留学アドバイザー")
st.write("志望国・専攻・IELTS・予算・学歴をもとに、海外大学出願の戦略を提案します。")

with st.sidebar:
    st.header("学生プロフィール")
    country = st.text_input("留学先の国", "イギリス")
    major = st.text_input("志望専攻", "コンピューターサイエンス")
    ielts = st.text_input("IELTSスコア", "6.5")
    budget = st.text_input("年間予算", "GBP 30,000")

education = st.text_area(
    "学歴・現在の状況",
    "日本の高校を卒業後、イギリスのファウンデーションコースに在籍中",
)

target_university = st.text_input("志望大学", "University of Manchester")

goal = st.text_area(
    "将来の目標",
    "イギリスの大学でコンピューターサイエンスを学び、将来は起業したい",
)

if st.button("アドバイスを作成"):
    if client is None:
        st.error("GEMINI_API_KEY が設定されていません。.env ファイルを確認してください。")
    else:
        prompt = f"""
あなたは、海外大学進学に詳しい実践的な留学アドバイザーです。

以下の学生プロフィールをもとに、現実的で具体的なアドバイスを日本語で作成してください。

学生プロフィール:
- 留学先の国: {country}
- 志望専攻: {major}
- IELTSスコア: {ielts}
- 年間予算: {budget}
- 学歴・現在の状況: {education}
- 志望大学: {target_university}
- 将来の目標: {goal}

必ず以下の見出しで回答してください:
1. 出願戦略
2. 足りない条件・リスク
3. おすすめの準備
4. 志望理由書の方向性
5. 今後30日間の行動プラン

条件:
- 甘すぎる評価はしない
- 具体的に書く
- 日本人学生に分かりやすい表現にする
- 大学の公式サイトで最新情報を確認すべきことも伝える
"""

        with st.spinner("アドバイスを作成中..."):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )

        st.markdown(response.text)

st.caption(
    "このアプリは一般的なアドバイスを提供するものであり、大学・ビザ・奨学金の公式情報の代替ではありません。"
)