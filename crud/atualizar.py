from database.conexao import conectar

def atualizar_jogo():
    print("\n---< ATUALIZAR JOGO >---")

    id_jogo = int(input("Informe o Código do jogo: "))

    conexao = conectar()
    cursor = conexao.cursor()

    sql_consulta = "SELECT * FROM jogos WHERE id = %s"

    cursor.execute(sql_consulta, (id_jogo,))

    jogo = cursor.fetchone()

    if jogo is None:
        print("\nJogo não encontrado!")
    else:
        print(f"\nJogo atual: {jogo[1]}")

        titulo = input("Novo título: ")
        genero = input("Novo gênero: ")
        plataforma = input("Nova plataforma: ")
        ano = int(input("Novo ano: "))
        nota = float(input("Nova nota: "))
        preco = float(input("Novo preço: "))
        foto_url = input("Nova URL da foto: ")

        sql = """
        UPDATE jogos
        SET titulo = %s,
            genero = %s,
            plataforma = %s,
            ano = %s,
            nota = %s,
            preco = %s,
            foto_url = %s
        WHERE id = %s
        """

        cursor.execute(
            sql,
            (titulo, genero, plataforma, ano, nota, preco, foto_url, id_jogo)
        )

        conexao.commit()

        print("\nJogo atualizado com sucesso!")

    cursor.close()
    conexao.close()
