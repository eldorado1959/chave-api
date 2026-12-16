# Importa a biblioteca oficial do Google
from google import genai

# Importa dotenv
from dotenv import load_dotenv

import os


load_dotenv()

# Cria o cliente usando a variável GEMINI_API_KEY
client = genai.Client(api_key=os.getenv("API_KEY"))

print("Chatbot Gemini iniciado!")
print("Digite 'exit' para encerrar.\n")

while True:
    # Recebe a pergunta
    question = input("Você: ").strip()

    # Não aceita mensagens vazias
    if question == "":
        print("Digite uma pergunta.\n")
        continue

    # Encerra o programa
    if question.lower() == "exit":
        print("Até logo!")
        break

    try:
        # Envia a pergunta ao Gemini
        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=question
        )

        # Exibe a resposta
        print("Gemini:", response.text, "\n")

    except Exception as erro:
        print("Não foi possível obter a resposta.")
        print("Detalhe:", erro)

# Libera os recursos do cliente
client.close()