from stt import listen
from tts import speak
from commands import exe_command

def main():
    speak("Olá! Eu sou sua assistente virtual. O que deseja fazer?")
    while True:
        command = listen()
        if command:
            if "sair" in command or "encerrar" in command:
                speak("Até logo!")
                break
            exe_command(command)

if __name__ == "__main__":
    main()
