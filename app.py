from dotenv import load_dotenv
import os
from huggingface_hub import InferenceClient
import streamlit as st

load_dotenv()

client = InferenceClient(
    api_key=os.getenv("HF_TOKEN")
)
st.title("Instagram Content Generator")

topic = st.text_input("Enter Topic")

tone = st.selectbox(
    "Select Tone",
    ["Funny", "Motivational", "Professional", "Romantic"]
)

if st.button("Generate"):

    try:
        with st.spinner("Generating your caption..."):

            response = client.chat.completions.create(
                model="Qwen/Qwen2.5-7B-Instruct",
                messages=[
                    {
                        "role": "user",
                        "content": f"""
Write one engaging Instagram caption.

Topic: {topic}
Tone: {tone}

Requirements:
- Maximum 80 words
- Add 3 relevant emojis
- End with 5 relevant hashtags
- Return only the caption.
"""
                    }
                ],
                max_tokens=100
            )

        caption = response.choices[0].message.content

        st.subheader("Generated Caption")
        st.write(caption)
        st.code(caption)

    except Exception as e:
        st.error("Something went wrong while generating the caption.")
        st.exception(e)