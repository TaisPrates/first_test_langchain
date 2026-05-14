from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage

llm = init_chat_model("ollama:llama3.2")

while True:
    pergunta = input("Você: ")

    if pergunta.lower() == "sair":
        break

    response = llm.invoke([
        SystemMessage(content="Você é um assistente que responde apenas em português do Brasil."),
        HumanMessage(content=pergunta)
    ])

    print("IA:", response.content)