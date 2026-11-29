import json
from database.conexao import conectar

def gerar_backup():
    print("\n---< BACKUP DOS DADOS (JSON) >---")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM jogos ORDER BY id")

    colunas = [coluna[0] for coluna in cursor.description]
    jogos = cursor.fetchall()

    cursor.close()
    conexao.close()

    lista = []

    for jogo in jogos:
        registro = {}
        for i in range(len(colunas)):
            valor = jogo[i]
            if colunas[i] in ("nota", "preco") and valor is not None:
                valor = float(valor)
            registro[colunas[i]] = valor
        lista.append(registro)

    with open("backup_jogos.json", "w", encoding="utf-8") as arquivo:
        json.dump(lista, arquivo, ensure_ascii=False, indent=4)

    print(f"\nBackup com {len(jogos)} registro(s) gerado: backup_jogos.json")
