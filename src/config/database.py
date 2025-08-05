import os
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.orm import sessionmaker, Session
from models.database_tables import Base
from dotenv import load_dotenv
from contextlib import contextmanager
from psycopg2.errors import DuplicateDatabase

_ = load_dotenv()

db_url = os.getenv("POSTGRES_URL")
db_name = os.getenv("POSTGRES_DATABASE")

engine = create_engine(
    url=db_url+db_name,
    isolation_level="AUTOCOMMIT",
    pool_size=2,
    max_overflow=5,
    pool_timeout=30,
    pool_recycle=600,
    connect_args={"connect_timeout": 10},
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db(session: sessionmaker = SessionLocal) -> Session:
    db = session()
    try:
        yield db
    finally:
        db.close()
        
@contextmanager
def db_session(session: sessionmaker = SessionLocal):
    db = next(get_db(session))
    try:
        yield db
    finally:
        db.close()
        
def database_is_exists() -> bool:
    try:
        with db_session() as db:
            db.execute(
                text(
                    f"SELECT 1 FROM pg_catalog.pg_database WHERE datname = '{db_name}'"
                )
            )
            return True
    except Exception as e:
        return False
    
def auto_create_tables():
    try:
        with db_session(db) as db:
            Base.metadata.create_all(engine)
    except Exception as e:
        db.rollback()
        print(f"Erro ao criar as tabelas: {e}")
    finally:
        db.close()

    
def create_database_if_not_exists():
    SQL_GET = f"SELECT 1 FROM pg_catalog.pg_database WHERE datname = '{db_name}'"
    connection_url = db_url.rsplit("/", 1)[0] + "/postgres"
    engine_create_db = create_engine(
        connection_url,
        isolation_level="AUTOCOMMIT",
        pool_size=1,
        max_overflow=1,
        pool_timeout=30,
        pool_recycle=600,
        connect_args={"connect_timeout": 10},
    )

    SessionCreateDB = sessionmaker(
        autocommit=False, autoflush=False, bind=engine_create_db
    )

    try:
        with db_session(SessionCreateDB) as db:
            result = db.execute(text(SQL_GET))
            exists = result.scalar()
            if exists is None:
                SQL_CREATE = f'CREATE DATABASE "{db_name}"'
                db.execute(text(SQL_CREATE))
                auto_create_tables()
            else:
                print('Banco já existe')
                
    except DuplicateDatabase:
        pass
    except Exception as e:
        print(f"Erro ao criar o banco de dados: {e}")


create_database_if_not_exists()


def verify_tables():
    try:
        with db_session() as db:
            created = False
            inspector = inspect(db.get_bind())
            for table in Base.metadata.sorted_tables:
                if not inspector.has_table(table.name):
                    print(f"Tabela {table.name} não existe. Criando tabela...")
                    Base.metadata.create_all(bind=db.get_bind(), tables=[table])
                    created = True
            if not created:
                print("Todas as tabelas já existem.")
            else:
                print("Tabelas verificadas e criadas se necessário.")
    except Exception as e:
        print(f"Erro ao verificar ou criar tabelas: {e}")

verify_tables()