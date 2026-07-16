import streamlit as st
from openai import OpenAI

client = OpenAI(
    api_key=st.secrets["MINIMAX_API_KEY"],
    base_url=st.secrets["MINIMAX_BASE_URL"],   # e.g. https://api.minimaxi.chat/v1
)


st.title("3-Bullet Summarizer")
st.write("Paste any text. Get 3 bullets.")

text = st.text_area("Your text", height=200)

if st.button("Summarize"):
    if not text.strip():
        st.warning("Paste some text first.")
    else:
        with st.spinner("Summarizing..."):
            response = client.chat.completions.create(
                model=st.secrets["MINIMAX_MODEL"],  # e.g. "minimax-3b"
                messages=[
                    {"role": "user", "content": f"Summarize the following in 3 bullets:\n\n{text}"}
                ],
            )
        st.subheader("Summary")
        st.write(response.choices[0].message.content)

