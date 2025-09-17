# Desafio de Projeto: Criando um Sistema de Assistência Virtual do Zero

## 📌 Objetivo:
O projeto consiste em desenvolver um sistema de assistência virtual, utilizando PLN (**Processamento de Linguagem Natural**). O sistema deve obedecer aos seguintes requisitos:
- Um módulo para transformação de texto em áudio (**text to speech**).
- Um módulo para transformação de fala (**linguagem natural humana**) em texto (**speech to text**).
  - Deve acionar, por comando de voz, algumas funções automatizadas, como por exemplo: 
    - *abrir uma pesquisa no **Wikipedia**.* 
    - *abrir o **Youtube**.*
    - *apresentar a localização da farmácia mais próxima no **Google Maps**.*

## 🤖 Sistema de Assistência Virtual
Alguma das funções automatizadas do comando de voz da assistente virtual:
- *"Abra o Facebook."*
- *"Abra o YouTube."*
- *"Procure farmácias próximas no Google Maps."*
- *"Abra o Instagram."*
Para mais informações acesse o arquivo de [comandos](commands.py).

## ⚙️ Como Rodar o Projeto:
Primeiramente, baixe todas as [dependências](requirements.txt) do projeto.
Então, execute a [main](main.py).

## 📊 Resultados:
- Sistema implementado com conversão de fala em texto (**STT**) e texto em fala (**TTS**), garantindo interação bidirecional.
- Suporte a múltiplas ações automatizadas.
- Código dividido em camadas independentes (`stt.py`, `tts.py`, `commands.py`, `main.py`), facilitando manutenção e expansão.
- Interface de uso simplificada com feedback em áudio, permitindo uso inclusivo e experiência próxima de um assistente virtual real.

## 📝 Considerações Finais:
O projeto demonstrou a viabilidade de um assistente virtual simplificado, baseado em Processamento de Linguagem Natural e módulos de STT/TTS. A arquitetura modular permitiu a integração de comandos por voz para automação de tarefas online, como acesso a plataformas e serviços de mapas.