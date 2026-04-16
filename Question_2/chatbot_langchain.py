# Importo os módulos do sistema para acessar variáveis de ambiente.
import os

# Importo load_dotenv para carregar a chave da OpenAI do arquivo .env.
from dotenv import load_dotenv

# Importo ChatOpenAI para usar o modelo de linguagem da OpenAI via LangChain.
from langchain_openai import ChatOpenAI

# Importo ChatPromptTemplate para estruturar o prompt do chatbot.
from langchain.prompts import ChatPromptTemplate

# Importo StrOutputParser para converter a resposta do modelo em texto simples.
from langchain_core.output_parsers import StrOutputParser

# Carrego as variáveis do arquivo .env.
load_dotenv()

# Recupero a chave da API da OpenAI do ambiente.
openai_api_key = os.getenv("OPENAI_API_KEY")

# Instancio o modelo da OpenAI via LangChain.
# Aqui escolho um modelo de chat para responder perguntas sobre Python.
llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=openai_api_key,
    temperature=0.2
)

# Crio o template de prompt que guia o comportamento do chatbot.
prompt = ChatPromptTemplate.from_messages([
    # Defino a mensagem de sistema para especializar o bot em Python.
    ("system", "Você é um assistente especialista em programação Python. Responda de forma didática, clara e com exemplos."),
    
    # Defino a mensagem do usuário com a pergunta que será preenchida dinamicamente.
    ("human", "{pergunta}")
])

# Crio o parser de saída para transformar a resposta em string.
output_parser = StrOutputParser()

# Monto a cadeia do LangChain combinando prompt, modelo e parser.
chain = prompt | llm | output_parser

# Crio a função principal do chatbot.
def executar_chatbot():
    # Exibo uma mensagem inicial para o usuário.
    print("Chatbot Python com LangChain e OpenAI")
    print("Digite sua pergunta ou escreva 'sair' para encerrar.\n")

    # Inicio um loop para conversar continuamente.
    while True:
        # Recebo a pergunta digitada pelo usuário.
        pergunta = input("Você: ")

        # Verifico se o usuário quer encerrar o programa.
        if pergunta.lower() == "sair":
            # Exibo mensagem de encerramento.
            print("Encerrando o chatbot...")
            # Saio do loop.
            break

        # Envio a pergunta para a chain do LangChain e recebo a resposta.
        resposta = chain.invoke({"pergunta": pergunta})

        # Exibo a resposta do chatbot.
        print(f"\nBot: {resposta}\n")

# Verifico se este arquivo está sendo executado diretamente.
if __name__ == "__main__":
    # Chamo a função principal do chatbot.
    executar_chatbot()