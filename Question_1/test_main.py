# Importo TestClient para testar a API sem subir servidor manualmente.
from fastapi.testclient import TestClient

# Importo create_engine para montar um banco de teste.
from sqlalchemy import create_engine

# Importo sessionmaker para criar sessões de teste.
from sqlalchemy.orm import sessionmaker

# Importo StaticPool para manter o banco em memória durante os testes.
from sqlalchemy.pool import StaticPool

# Importo a aplicação principal.
from main import app

# Importo Base e get_db para sobrescrever a dependência do banco.
from database import Base, get_db

# Crio uma URL de SQLite em memória para os testes.
SQLALCHEMY_DATABASE_URL = "sqlite://"

# Crio um engine específico de teste.
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

# Crio uma sessão local de teste.
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Crio as tabelas no banco de teste.
Base.metadata.create_all(bind=engine)

# Crio uma função para fornecer a sessão de teste no lugar da sessão real.
def override_get_db():
    # Abro a sessão de teste.
    db = TestingSessionLocal()
    try:
        # Entrego a sessão para a aplicação.
        yield db
    finally:
        # Fecho a sessão após o teste.
        db.close()

# Sobrescrevo a dependência original do banco.
app.dependency_overrides[get_db] = override_get_db

# Instancio o cliente de teste.
client = TestClient(app)

# Testo a criação de um livro.
def test_criar_livro():
    # Envio uma requisição POST com os dados do livro.
    response = client.post(
        "/livros",
        json={
            "titulo": "Python para Iniciantes",
            "autor": "Vinicius Silva",
            "data_publicacao": "2024-01-10",
            "resumo": "Livro introdutório sobre Python."
        }
    )

    # Verifico se o status retornado foi 200.
    assert response.status_code == 200

    # Pego o JSON da resposta.
    data = response.json()

    # Valido os principais campos retornados.
    assert data["titulo"] == "Python para Iniciantes"
    assert data["autor"] == "Vinicius Silva"
    assert "id" in data

# Testo a busca de livros por título.
def test_buscar_livro_por_titulo():
    # Primeiro cadastro um livro para garantir que ele exista no banco.
    client.post(
        "/livros",
        json={
            "titulo": "FastAPI na Prática",
            "autor": "João Souza",
            "data_publicacao": "2023-08-20",
            "resumo": "Guia prático de FastAPI."
        }
    )

    # Depois faço a busca pelo termo do título.
    response = client.get("/livros", params={"busca": "FastAPI"})

    # Verifico se a requisição foi bem-sucedida.
    assert response.status_code == 200

    # Transformo a resposta em lista Python.
    data = response.json()

    # Confirmo que pelo menos um livro foi encontrado.
    assert len(data) >= 1

    # Confirmo que existe um livro com o título esperado.
    assert any("FastAPI" in livro["titulo"] for livro in data)

# Testo a busca de livros por autor.
def test_buscar_livro_por_autor():
    # Cadastro um livro com um autor específico.
    client.post(
        "/livros",
        json={
            "titulo": "APIs Modernas",
            "autor": "Maria Oliveira",
            "data_publicacao": "2022-05-15",
            "resumo": "Conceitos modernos de desenvolvimento de APIs."
        }
    )

    # Busco pelo nome da autora.
    response = client.get("/livros", params={"busca": "Maria Oliveira"})

    # Verifico se a resposta veio correta.
    assert response.status_code == 200

    # Leio os dados retornados.
    data = response.json()

    # Confirmo que há resultado.
    assert len(data) >= 1

    # Confirmo que ao menos um livro da autora foi encontrado.
    assert any(livro["autor"] == "Maria Oliveira" for livro in data)