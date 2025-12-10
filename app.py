import streamlit as st
import google.generativeai as genai
import os

st.set_page_config(page_title="金庸武俠生成器", page_icon="⚔️")
st.title("⚔️ 金庸風格：自創武功鑑定機")
st.markdown("### 彰化師範大學 | 國文學系 AI 專案")

# 讀取金鑰
api_key = st.secrets.get("GOOGLE_API_KEY")

# 核心指令
SYSTEM_PROMPT = """
你現在是金庸武俠世界中「瑯嬛福地」的守護者，也是一位博古通今的武學大宗師。
當玩家輸入一個「自創武功名稱」時，你必須：
1. 分析名稱意義，判斷屬性（剛猛/陰柔/邪派/道家）與兵器。
2. 模仿金庸筆觸，半文半白，包含來歷、招式描述、副作用。
3. 給予評級與犀利點評。
4. 生成一段英文 Image Prompt (Chinese ink wash painting style, wuxia atmosphere)。

請嚴格按照以下 Markdown 格式輸出：
### 📜 武功鑑定書：[名稱]
**【武學屬性】**：...
**【綜合評級】**：...
**【心法總綱】**：> ...
**【招式詳解】**：...
**【江湖傳聞】**：...
**【大宗師點評】**：...
**【視覺化想像 (Image Prompt)】**：`...`
"""

# 畫面邏輯
user_input = st.text_input("請輸入自創武功名稱 (例如：珍珠奶茶劍法)", "")
if st.button("開始鑑定"):
    if not api_key:
        st.error("❌ 尚未設定 API Key，請聯絡管理員 (士緯)。")
        st.stop()
    if not user_input:
        st.warning("請輸入名字！")
        st.stop()

    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(model_name="gemini-1.5-flash", system_instruction=SYSTEM_PROMPT)
        with st.spinner('大宗師正在翻閱古籍...'):
            response = model.generate_content(user_input)
            st.markdown("---")
            st.markdown(response.text)
            st.success("鑑定完成！")
    except Exception as e:
        st.error(f"發生錯誤：{e}")


