import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

def conectar():
    conexao = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port="5432",
        sslmode="require"
    )

    return conexao


def criar_tabela():
    conexao = conectar()
    cursor = conexao.cursor()

    sql_tabela = """
    CREATE TABLE IF NOT EXISTS jogos (
        id SERIAL PRIMARY KEY,
        titulo VARCHAR(100) NOT NULL,
        genero VARCHAR(50),
        plataforma VARCHAR(50),
        ano INTEGER,
        nota NUMERIC(3,1),
        preco NUMERIC(8,2),
        foto_url TEXT
    )
    """

    cursor.execute(sql_tabela)
    conexao.commit()

    cursor.close()
    conexao.close()

    print("Tabela de jogos criada com sucesso!")