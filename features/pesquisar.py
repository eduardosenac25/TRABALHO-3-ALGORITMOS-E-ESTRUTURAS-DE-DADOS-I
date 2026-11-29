from database.conexao import conectar
from crud.listar import mostrar_jogo

def pesquisar_jogos():
    print("\n---< PESQUISA AVANÇADA >---")
    print("(deixe em branco o filtro que não quiser usar)")

    genero = input("Gênero: ").strip()
    plataforma = input("Plataforma: ").strip()
    nota_min = input("Nota mínima: ").strip()
    ano_min = input("Ano mínimo: ").strip()

    sql = "SELECT * FROM jogos WHERE 1 = 1"
    valores = []

    if genero != "":
        sql += " AND genero ILIKE %s"
        valores.append(f"%{genero}%")

    if plataforma != "":
        sql += " AND plataforma ILIKE %s"
        valores.append(f"%{plataforma}%")

    if nota_min != "":
        sql += " AND nota >= %s"
        valores.append(float(nota_min))

    if ano_min != "":
        sql += " AND ano >= %s"
        valores.append(int(ano_min))

    sql += " ORDER BY nota DESC"

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute(sql, valores)

    jogos = cursor.fetchall()

    if len(jogos) == 0:
        print("\nNenhum jogo encontrado com esses filtros.")
    else:
        print(f"\n{len(jogos)} jogo(s) encontrado(s):")
        for jogo in jogos:
            mostrar_jogo(jogo)

    cursor.close()
    conexao.close()
