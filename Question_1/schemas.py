# Importo BaseModel para criar schemas de validação com Pydantic.
from pydantic import BaseModel

# Crio o schema de entrada para cadastro de livro.
class LivroCreate(BaseModel):
    # Recebo o título do livro.
    titulo: str

    # Recebo o autor do livro.
    autor: str

    # Recebo a data de publicação do livro.
    data_publicacao: str

    # Recebo o resumo do livro.
    resumo: str

# Crio o schema de saída para retorno da API.
class LivroResponse(BaseModel):
    # Retorno o id gerado no banco.
    id: int

    # Retorno o título do livro.
    titulo: str

    # Retorno o autor do livro.
    autor: str

    # Retorno a data de publicação.
    data_publicacao: str

    # Retorno o resumo.
    resumo: str

    # Ativo o modo ORM para o Pydantic converter objetos do SQLAlchemy.
    class Config:
        from_attributes = True