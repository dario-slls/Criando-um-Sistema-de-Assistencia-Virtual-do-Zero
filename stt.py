import speech_recognition as sr
from tts import speak

def listen() -> str:
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Fale algo...")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio, language = "pt-BR")
        print("✅ Você disse:", text)
        return text.lower()
    except sr.UnknownValueError:
        speak("Não entendi o que você disse.")
        return ""
    except sr.RequestError:
        speak("Erro de conexão com o serviço de reconhecimento.")
        return ""
