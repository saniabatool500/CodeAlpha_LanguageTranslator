
import streamlit as st
from deep_translator import MyMemoryTranslator

st.set_page_config(page_title="AI Language Translator", page_icon="🌍")

st.title("🌍 AI Language Translator")
st.write("Translate text from one language to another.")

languages = {
    "English": "en-GB",
    "Urdu": "ur-PK",
    "Arabic": "ar-SA",
    "French": "fr-FR",
    "Spanish": "es-ES",
    "German": "de-DE",
    "Hindi": "hi-IN",
    "Italian": "it-IT",
    "Turkish": "tr-TR"
}

text = st.text_area("Enter your text:")

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox("Source Language", list(languages.keys()))

with col2:
    target = st.selectbox(
        "Target Language",
        list(languages.keys()),
        index=1
    )

if st.button("Translate", type="primary"):

    if not text.strip():
        st.warning("Please enter text.")

    elif source == target:
        st.warning("Select different languages.")

    else:
        try:
            result = MyMemoryTranslator(
                source=languages[source],
                target=languages[target]
            ).translate(text)

            st.subheader("Translated Text")
            st.success(result)

        except Exception as e:
            st.error("Translation service is temporarily unavailable.")
            st.code(str(e))

st.divider()
st.caption("CodeAlpha AI Internship Project")

