# Importo create_engine para criar a conexão com o banco SQLite.
from sqlalchemy import create_engine

# Importo sessionmaker para criar sessões de acesso ao banco.
from sqlalchemy.orm import sessionmaker

# Importo declarative_base para definir meus modelos ORM.
from sqlalchemy.orm import declarative_base

# Defino a URL do banco SQLite local.
SQLALCHEMY_DATABASE_URL = "sqlite:///./biblioteca.db"

# Crio o engine do SQLAlchemy apontando para o SQLite.
# Como estou usando SQLite, preciso passar check_same_thread=False.
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Crio a fábrica de sessões do banco.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Crio a classe base que será usada pelos meus modelos.
Base = declarative_base()

# Crio uma função geradora para abrir e fechar a sessão do banco em cada requisição.
def get_db():
    # Abro uma nova sessão com o banco.
    db = SessionLocal()
    try:
        # Entrego essa sessão para a rota que estiver usando.
        yield db
    finally:
        # Fecho a sessão ao final para evitar vazamento de conexão.
        db.close()