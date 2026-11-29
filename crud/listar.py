from database.conexao import conectar

def mostrar_jogo(jogo):
    print(f"\nCódigo: {jogo[0]}")
    print(f"Título: {jogo[1]}")
    print(f"Gênero: {jogo[2]}")
    print(f"Plataforma: {jogo[3]}")
    print(f"Ano: {jogo[4]}")
    print(f"Nota: {jogo[5]}")
    print(f"Preço: R$ {jogo[6]}")
    print(f"Foto: {jogo[7]}")


def listar_jogos():
    print("\n---< LISTAGEM DE JOGOS >---")

    conexao = conectar()
    cursor = conexao.cursor()

    sql = "SELECT * FROM jogos ORDER BY id"

    cursor.execute(sql)

    jogos = cursor.fetchall()

    if len(jogos) == 0:
        print("Nenhum jogo cadastrado.")
    else:
        for jogo in jogos:
            mostrar_jogo(jogo)

    cursor.close()
    conexao.close()
