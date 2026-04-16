# Prova Backend com Foco em IA  
**Candidato:** Paulo Vinicius Meireles

Este repositório contém as soluções em **Python** para as 3 questões da prova prática de **Desenvolvedor Backend com foco em IA**.  
As implementações foram organizadas de forma separada para facilitar a leitura, execução e avaliação técnica.

---

## Visão Geral

As soluções desenvolvidas contemplam os seguintes temas:

1. **Questão 1:** API de biblioteca virtual com **FastAPI**, **SQLite** e **testes unitários**
2. **Questão 2:** Chatbot com **LangChain** integrado a um modelo da **OpenAI**
3. **Questão 3:** Busca semântica com **embeddings** e **FAISS**

---

# Questão 1 — API de Biblioteca Virtual com FastAPI

## Objetivo
Desenvolver uma API simples para cadastro e consulta de livros em uma biblioteca virtual.

## Funcionalidades implementadas
- Cadastro de livros com os campos:
  - título
  - autor
  - data de publicação
  - resumo
- Consulta de livros por:
  - título
  - autor
- Persistência dos dados em banco **SQLite**
- Testes unitários dos endpoints

## Tecnologias utilizadas
- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pytest
- TestClient

## Estrutura sugerida
```bash
app/
├── main.py
├── database.py
├── models.py
├── schemas.py
└── test_main.py
```

## Endpoints principais
### `POST /livros`
Responsável por cadastrar um novo livro.

### `GET /livros?busca=texto`
Responsável por consultar livros por título ou autor.

## Como executar
```bash
pip install fastapi uvicorn sqlalchemy pydantic pytest httpx
uvicorn main:app --reload
```

## Como executar os testes
```bash
pytest -v
```

## Resumo técnico
Nesta solução, foi criada uma API REST utilizando **FastAPI** com documentação automática, validação de dados com **Pydantic**, persistência em **SQLite** via **SQLAlchemy** e testes automatizados para validar os endpoints de cadastro e busca.

---

# Questão 2 — Chatbot com LangChain e OpenAI

## Objetivo
Desenvolver um chatbot capaz de responder perguntas sobre programação em Python utilizando um modelo de linguagem.

## Funcionalidades implementadas
- Recebe perguntas do usuário via terminal
- Usa **LangChain** para estruturar o fluxo da conversa
- Integra com a API da **OpenAI**
- Retorna respostas detalhadas sobre Python

## Tecnologias utilizadas
- Python
- LangChain
- langchain-openai
- python-dotenv
- OpenAI API

## Arquivo principal sugerido
```bash
chatbot_langchain.py
```

## Exemplo de uso
Pergunta:
```python
Como criar uma lista em Python?
```

Resposta esperada:
```python
Uma lista em Python pode ser criada com colchetes, por exemplo:
minha_lista = [1, 2, 3]
```

## Como executar
1. Criar um arquivo `.env` com sua chave:
```env
OPENAI_API_KEY=sua_chave_aqui
```

2. Instalar dependências:
```bash
pip install langchain langchain-openai python-dotenv
```

3. Executar:
```bash
python chatbot_langchain.py
```

## Resumo técnico
A solução utiliza **LangChain** para organizar o prompt, enviar a pergunta do usuário ao modelo da **OpenAI** e retornar uma resposta textual. O chatbot foi configurado para atuar como especialista em programação Python e responder de forma clara e didática.

---

# Questão 3 — Busca Semântica com Embeddings e FAISS

## Objetivo
Construir um sistema de busca semântica de documentos utilizando embeddings e vector store.

## Funcionalidades implementadas
- Criação de um conjunto de documentos de texto
- Geração de embeddings dos documentos
- Armazenamento em uma vector store com **FAISS**
- Busca por similaridade semântica a partir de uma consulta textual

## Tecnologias utilizadas
- Python
- LangChain
- OpenAI Embeddings
- FAISS
- python-dotenv

## Arquivo principal sugerido
```bash
busca_semantica_faiss.py
```

## Como executar
1. Criar um arquivo `.env` com sua chave:
```env
OPENAI_API_KEY=sua_chave_aqui
```

2. Instalar dependências:
```bash
pip install langchain langchain-openai langchain-community faiss-cpu python-dotenv
```

3. Executar:
```bash
python busca_semantica_faiss.py
```

## Exemplo de consulta
```python
Como funciona busca vetorial com embeddings?
```

## Resultado esperado
O sistema retorna os documentos mais relevantes com base na similaridade de significado da consulta, mesmo quando as palavras não são exatamente iguais às dos textos indexados.

## Resumo técnico
Nesta solução, os documentos são transformados em vetores numéricos usando embeddings. Esses vetores são armazenados no **FAISS**, permitindo recuperação semântica eficiente. Essa abordagem é útil em sistemas de busca inteligente, RAG e recomendação contextual.

---

# Dependências por questão

## Questão 1
```bash
fastapi
uvicorn
sqlalchemy
pydantic
pytest
httpx
```

## Questão 2
```bash
langchain
langchain-openai
python-dotenv
```

## Questão 3
```bash
langchain
langchain-openai
langchain-community
faiss-cpu
python-dotenv
```

---

# Observações Finais

As três soluções foram desenvolvidas em **Python**, seguindo os requisitos propostos na prova:

- uso de framework backend moderno
- integração com IA generativa
- uso de embeddings e busca vetorial
- organização clara do código
- foco em legibilidade e explicação da lógica implementada

Este material foi preparado por **Paulo Vinicius Meireles** como resposta técnica para o processo seletivo.
