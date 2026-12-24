
import streamlit as st
from openai import OpenAI
import os

st.set_page_config(
    page_title="CaptionAI",
    page_icon="✨",
    layout="centered"
)

st.title("✨ CaptionAI")
st.caption("AI-powered Shorts & Reels Caption Generator")

try:
    api_key = st.secrets.get(
        "OPENAI_API_KEY",
        os.getenv("OPENAI_API_KEY", "")
    )
except Exception:
    api_key = os.getenv("OPENAI_API_KEY", "")

if not api_key:
    st.error("API key is not configured.")
    st.stop()

client = OpenAI(api_key=api_key)

transcript = st.text_area(
    "Paste your video transcript",
    height=180,
    placeholder="Paste your podcast or video dialogue..."
)

platform = st.selectbox(
    "Choose platform",
    ["Both", "YouTube Shorts", "Instagram Reels"]
)

language = st.selectbox(
    "Choose language",
    ["Hinglish", "Hindi", "English"]
)

tone = st.selectbox(
    "Choose style",
    ["Viral", "Professional", "Motivational", "Informative"]
)

if st.button("✨ Generate Captions", use_container_width=True):

    if not transcript.strip():
        st.warning("Please enter your video transcript.")

    else:
        with st.spinner("Generating your captions..."):

            try:
                model = os.getenv(
                    "OPENAI_MODEL",
                    "gpt-6.3-astra"
                )

                prompt = f"""
                You are a professional social media content writer.

                Analyze this transcript:
                {transcript}

                Platform: {platform}
                Language: {language}
                Style: {tone}

                Generate:
                1. Five attractive titles
                2. Three descriptions
                3. Fifteen relevant hashtags
                4. Ten SEO keywords
                5. Three thumbnail text ideas

                Keep all facts accurate.
                Avoid misleading claims.
                Write in the selected language.
                """

                response = client.responses.create(
                    model=model,
                    input=prompt
                )

                result = response.output_text

                st.success("Captions generated!")
                st.markdown(result)

                st.download_button(
                    "Download captions",
                    data=result,
                    file_name="captionai.txt",
                    mime="text/plain"
                )

            except Exception as error:
                st.error(f"Error: {error}")
