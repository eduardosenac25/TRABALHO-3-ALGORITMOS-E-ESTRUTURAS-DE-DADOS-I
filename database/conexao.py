import psycopg2

def conectar():
    conexao = psycopg2.connect(
        host="ep-morning-union-ber4ma16-pooler.c-9.us-east-2.aws.neon.tech",
        dbname="neondb",
        user="neondb_owner",
        password="npg_2yY8qRZAzsJF",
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
