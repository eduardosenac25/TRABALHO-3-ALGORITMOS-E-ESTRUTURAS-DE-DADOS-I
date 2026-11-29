from database.conexao import conectar
from crud.listar import mostrar_jogo

def consultar_jogo():
    print("\n---< CONSULTAR JOGO >---")

    id_jogo = int(input("Informe o Código do jogo: "))

    conexao = conectar()
    cursor = conexao.cursor()

    sql = "SELECT * FROM jogos WHERE id = %s"

    cursor.execute(sql, (id_jogo,))

    jogo = cursor.fetchone()

    if jogo is None:
        print("\nJogo não encontrado!")
    else:
        mostrar_jogo(jogo)

    cursor.close()
    conexao.close()
