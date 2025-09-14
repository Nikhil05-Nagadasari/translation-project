import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS

# Languages for Deep Translator
translate_langs = {
    "English": "english",
    "Telugu": "telugu",
    "Hindi": "hindi",
    "French": "french",
    "Spanish": "spanish",
    "German": "german",
    "Tamil": "tamil",
    "Kannada": "kannada",
    "Malayalam": "malayalam"
}

# Languages for gTTS (ISO codes)
tts_langs = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml"
}

# Translation function
def translate(text, target_lang):
    try:
        result = GoogleTranslator(source="auto", target=translate_langs[target_lang]).translate(text)
        return result
    except Exception as e:
        return f"⚠️ Translation error: {str(e)}"

# Streamlit UI
st.title("🌍 Multi-Language Translator with Voice 🔊")

text = st.text_area("Enter your text:")

source_lang = st.selectbox("Source Language", list(translate_langs.keys()))
target_lang = st.selectbox("Target Language", list(translate_langs.keys()))

if st.button("Translate"):
    if text.strip():
        result = translate(text, target_lang)
        st.success(result)

        # ✅ Text-to-Speech
        if target_lang in tts_langs:
            try:
                tts = gTTS(result, lang=tts_langs[target_lang])  # 👈 correct dictionary
                audio_file = "output.mp3"
                tts.save(audio_file)

                st.audio(audio_file, format="audio/mp3")

                with open(audio_file, "rb") as file:
                    st.download_button("Download Audio 🔽", file, "translation.mp3")
            except Exception as e:
                st.warning(f"🔇 Audio not available: {e}")
        else:
            st.warning("🔇 Audio not supported for this language.")
