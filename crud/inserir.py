from database.conexao import conectar

def inserir_jogo():
    print("\n---< CADASTRAR JOGO >---")

    titulo = input("Título: ")
    genero = input("Gênero: ")
    plataforma = input("Plataforma: ")
    ano = int(input("Ano: "))
    nota = float(input("Nota: "))
    preco = float(input("Preço: "))
    foto_url = input("URL da foto: ")

    conexao = conectar()
    cursor = conexao.cursor()

    sql = """
    INSERT INTO jogos (titulo, genero, plataforma, ano, nota, preco, foto_url)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    cursor.execute(sql, (titulo, genero, plataforma, ano, nota, preco, foto_url))

    conexao.commit()

    cursor.close()
    conexao.close()

    print("\nJogo cadastrado com sucesso!")
