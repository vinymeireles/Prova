# Importo Column para definir colunas da tabela.
from sqlalchemy import Column

# Importo Integer para o campo id.
from sqlalchemy import Integer

# Importo String para os campos de texto.
from sqlalchemy import String

# Importo Text para armazenar o resumo com mais liberdade de tamanho.
from sqlalchemy import Text

# Importo a Base criada no arquivo database.
from database import Base

# Crio o modelo Livro que será mapeado para a tabela no banco.
class Livro(Base):
    # Defino o nome da tabela no banco.
    __tablename__ = "livros"

    # Crio a coluna id como chave primária e índice.
    id = Column(Integer, primary_key=True, index=True)

    # Crio a coluna titulo como texto obrigatório e indexado.
    titulo = Column(String, nullable=False, index=True)

    # Crio a coluna autor como texto obrigatório e indexado.
    autor = Column(String, nullable=False, index=True)

    # Crio a coluna data_publicacao como texto obrigatório.
    # Aqui deixo string por simplicidade da API e da prova.
    data_publicacao = Column(String, nullable=False)

    # Crio a coluna resumo como texto obrigatório.
    resumo = Column(Text, nullable=False)