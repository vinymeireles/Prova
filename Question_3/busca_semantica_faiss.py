# Importo FAISS do ecossistema LangChain para criar a vector store.
from langchain_community.vectorstores import FAISS

# Importo OpenAIEmbeddings para gerar embeddings dos documentos.
from langchain_openai import OpenAIEmbeddings

# Importo Document para estruturar os textos como documentos.
from langchain.schema import Document

# Importo os para usar variáveis de ambiente.
import os

# Importo load_dotenv para carregar a chave da OpenAI.
from dotenv import load_dotenv

# Carrego as variáveis de ambiente do arquivo .env.
load_dotenv()

# Recupero a chave da OpenAI.
openai_api_key = os.getenv("OPENAI_API_KEY")

# Crio uma lista de documentos de exemplo.
# Aqui eu simulo artigos ou posts de blog, como a prova sugeriu.
documentos = [
    Document(page_content="Python é uma linguagem de programação de alto nível muito usada em automação, dados e inteligência artificial."),
    Document(page_content="FastAPI é um framework moderno para construção de APIs rápidas e tipadas em Python."),
    Document(page_content="LangChain é uma biblioteca que facilita a criação de aplicações com modelos de linguagem."),
    Document(page_content="FAISS é uma biblioteca otimizada para busca vetorial e similaridade entre embeddings."),
    Document(page_content="Embeddings transformam textos em vetores numéricos, permitindo comparar significado semântico.")
]

# Instancio o gerador de embeddings da OpenAI.
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    api_key=openai_api_key
)

# Crio a vector store FAISS a partir da lista de documentos e embeddings.
vectorstore = FAISS.from_documents(documentos, embeddings)

# Crio uma função para realizar a busca semântica.
def buscar_documentos(consulta: str, k: int = 3):
    # Faço a busca por similaridade retornando os k documentos mais relevantes.
    resultados = vectorstore.similarity_search(consulta, k=k)

    # Retorno os resultados encontrados.
    return resultados

# Crio uma função principal para demonstrar o funcionamento.
def executar_demo():
    # Defino uma consulta de exemplo.
    consulta = "Como funciona busca vetorial com embeddings?"

    # Exibo a consulta usada.
    print(f"Consulta: {consulta}\n")

    # Chamo a função de busca.
    resultados = buscar_documentos(consulta)

    # Exibo os documentos encontrados.
    print("Documentos mais relevantes:\n")

    # Percorro os resultados encontrados.
    for i, doc in enumerate(resultados, start=1):
        # Imprimo a posição do resultado e o conteúdo do documento.
        print(f"{i}. {doc.page_content}\n")

# Verifico se o arquivo está sendo executado diretamente.
if __name__ == "__main__":
    # Executo a demonstração da busca semântica.
    executar_demo()