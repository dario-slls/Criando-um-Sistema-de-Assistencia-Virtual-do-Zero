import webbrowser
from tts import speak

def exe_command(command: str):
    if "facebook" in command:
        speak("Abra o Facebook.")
        webbrowser.open("https://www.facebook.com")
    elif "youtube" in command:
        speak("Abra o YouTube.")
        webbrowser.open("https://www.youtube.com")
    elif "farmácia" in command:
        speak("Procure farmácias próximas no Google Maps.")
        webbrowser.open("https://www.google.com/maps/search/farmácia+perto+de+mim")
    elif "instagram" in command:
        speak("Abra o Instagram.")
        webbrowser.open("https://www.instagram.com")
    elif "amazon" in command:
        speak("Abra a Amazon.")
        webbrowser.open("https://www.amazon.com")
    elif "google" in command:
        speak("Abra o Google.")
        webbrowser.open("https://www.google.com")
    elif "spotify" in command:
        speak("Abra o Spotify.")
        webbrowser.open("https://www.spotify.com")
    else:
        speak("Desculpe, não entendi o comando.")
