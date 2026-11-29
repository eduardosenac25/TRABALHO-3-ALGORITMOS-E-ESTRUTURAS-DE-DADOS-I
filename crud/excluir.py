from database.conexao import conectar

def excluir_jogo():
    print("\n---< EXCLUIR JOGO >---")

    id_jogo = int(input("Informe o Código do jogo: "))

    conexao = conectar()
    cursor = conexao.cursor()

    sql_consulta = "SELECT * FROM jogos WHERE id = %s"

    cursor.execute(sql_consulta, (id_jogo,))

    jogo = cursor.fetchone()

    if jogo is None:
        print("\nJogo não encontrado!")
    else:
        print(f"\nJogo: {jogo[1]}")

        confirma = input("Deseja realmente excluir? (S/N): ")

        if confirma.upper() == "S":
            sql = "DELETE FROM jogos WHERE id = %s"

            cursor.execute(sql, (id_jogo,))

            conexao.commit()

            print("\nJogo excluído com sucesso!")
        else:
            print("\nExclusão cancelada!")

    cursor.close()
    conexao.close()
