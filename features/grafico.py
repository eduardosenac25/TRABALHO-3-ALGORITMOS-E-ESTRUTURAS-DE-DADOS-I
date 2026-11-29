import matplotlib.pyplot as plt
from database.conexao import conectar

def gerar_grafico():
    print("\n---< GRÁFICO DE JOGOS >---")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        SELECT genero, COUNT(*)
        FROM jogos
        GROUP BY genero
        ORDER BY COUNT(*) DESC
    """)
    por_genero = cursor.fetchall()

    cursor.execute("""
        SELECT plataforma, AVG(nota)
        FROM jogos
        GROUP BY plataforma
        ORDER BY AVG(nota) DESC
    """)
    por_plataforma = cursor.fetchall()

    cursor.close()
    conexao.close()

    if len(por_genero) == 0:
        print("Nenhum jogo cadastrado para gerar o gráfico.")
        return

    generos = [linha[0] for linha in por_genero]
    quantidades = [linha[1] for linha in por_genero]

    plataformas = [linha[0] for linha in por_plataforma]
    medias = [float(linha[1]) for linha in por_plataforma]

    figura, (grafico1, grafico2) = plt.subplots(1, 2, figsize=(16, 7))

    grafico1.bar(generos, quantidades, color="steelblue", width=0.6)
    grafico1.set_title("Quantidade de jogos por gênero", fontsize=12, pad=15)
    grafico1.set_xlabel("Gênero", fontsize=11, labelpad=10)
    grafico1.set_ylabel("Quantidade", fontsize=11, labelpad=10)
    grafico1.tick_params(axis="x", rotation=45, labelsize=9)
    grafico1.tick_params(axis="y", labelsize=9)
    grafico1.margins(x=0.05)
    for label in grafico1.get_xticklabels():
        label.set_ha('right')

    grafico2.bar(plataformas, medias, color="darkorange", width=0.6)
    grafico2.set_title("Nota média por plataforma", fontsize=12, pad=15)
    grafico2.set_xlabel("Plataforma", fontsize=11, labelpad=10)
    grafico2.set_ylabel("Nota média", fontsize=11, labelpad=10)
    grafico2.set_ylim(0, 10)
    grafico2.tick_params(axis="x", rotation=45, labelsize=9)
    grafico2.tick_params(axis="y", labelsize=9)
    grafico2.margins(x=0.05)
    for label in grafico2.get_xticklabels():
        label.set_ha('right')

    plt.subplots_adjust(wspace=0.35, left=0.07, right=0.97, top=0.88, bottom=0.22)
    plt.savefig("grafico_jogos.png")
    print("Gráfico salvo em grafico_jogos.png")
    plt.show()