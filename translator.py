import requests

# LibreTranslate public API URL
url = "https://libretranslate.com/translate"

def translate(text, source_lang="en", target_lang="te"):
    payload = {
        "q": text,
        "source": source_lang,
        "target": target_lang,
        "format": "text"
    }
    response = requests.post(url, data=payload)
    return response.json()["translatedText"]

# Example Tests
print("English → Telugu")
print("Hello →", translate("Hello", "en", "te"))

print("English → Hindi")
print("Good morning →", translate("Good morning", "en", "hi"))

print("Telugu → English")
print("హలో →", translate("హలో", "te", "en"))
