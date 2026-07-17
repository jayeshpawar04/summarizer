import streamlit as st
from openai import OpenAI

client = OpenAI(
    api_key=st.secrets["MINIMAX_API_KEY"],
    base_url=st.secrets["MINIMAX_BASE_URL"],   # e.g. https://api.minimaxi.chat/v1
)


st.title("3-Bullet Summarizer")
st.write("Paste any text. Get 3 bullets.")

text = st.text_area("Your text", height=200)

num_bullets = st.slider("How many bullets?", 2, 6, 3)

if st.button("Summarize"):
    if not text.strip():
        st.warning("Paste some text first.")
    elif len(text) > 20000:
        st.warning("That's very long — paste a shorter piece for now.")
    else:
        try:
            with st.spinner("Summarizing..."):
                response = client.chat.completions.create(
                    model=st.secrets["MINIMAX_MODEL"],
                    messages=[
                        {"role": "user", "content": f"Summarize the following in exactly {num_bullets} bullets:\n\n{text}"}
                    ],
                )
            st.subheader("Summary")
            st.write(response.choices[0].message.content)
        except Exception as e:
            st.error("Something went wrong calling the model. Try again.")
            st.caption(f"Details: {e}")
