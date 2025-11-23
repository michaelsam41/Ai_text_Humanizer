import streamlit as st
import  requests

# Replace this with your Ngrok public URL from FastAPI
API_URL = "https://lilian-subsinuous-peg.ngrok-free.dev/humanize"
API_KEY = "secret123"

st.title("AI Text Humanizer")
st.write("Enter AI-generated text below and get a humanized version.")

# Input text
ai_text = st.text_area("AI-generated text", height=200)

# Max tokens slider
max_tokens = st.slider("Max output tokens", 50, 512, 256)

if st.button("Humanize"):
    if not ai_text.strip():
        st.warning("Please enter some text first!")
    else:
        headers = {"Authorization": f"Bearer {API_KEY}"}
        payload = {"text": ai_text, "max_tokens": max_tokens}

        try:
            response = requests.post(API_URL, headers=headers, json=payload)
            response.raise_for_status()
            humanized_text = response.json().get("humanized_text", "")
            st.subheader("Humanized Text")
            st.write(humanized_text)
        except Exception as e:
            st.error(f"Error: {e}")
