import html
import webbrowser
from pathlib import Path
from database.conexao import conectar

def gerar_pagina():
    print("\n---< PÁGINA WEB >---")

    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM jogos ORDER BY titulo")
    jogos = cursor.fetchall()

    cursor.close()
    conexao.close()

    cards = ""

    for jogo in jogos:
        foto = html.escape(jogo[7] or "https://static.vecteezy.com/system/resources/previews/020/975/557/non_2x/steam-logo-steam-icon-transparent-free-png.png", quote=True)
        cards += f"""
        <div class="card">
            <img src="{foto}" alt="{html.escape(jogo[1])}">
            <h3>{html.escape(jogo[1])}</h3>
            <p><b>Gênero:</b> {html.escape(jogo[2] or "")}</p>
            <p><b>Plataforma:</b> {html.escape(jogo[3] or "")}</p>
            <p><b>Ano:</b> {jogo[4]}</p>
            <p><b>Nota:</b> {jogo[5]}</p>
            <p class="preco">R$ {jogo[6]}</p>
        </div>
        """

    pagina = f"""<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <title>GameVault</title>
    <style>
        body {{ font-family: Arial, sans-serif; background: #1b1b2f; color: #eee; margin: 0; padding: 20px; }}
        h1 {{ text-align: center; }}
        .lista {{ display: flex; flex-wrap: wrap; gap: 20px; justify-content: center; }}
        .card {{ background: #28284a; border-radius: 10px; padding: 15px; width: 220px; }}
        .card img {{ width: 100%; height: 280px; object-fit: cover; border-radius: 8px; }}
        .card h3 {{ margin: 10px 0 5px; }}
        .card p {{ margin: 3px 0; font-size: 14px; }}
        .preco {{ color: #7CFC9A; font-weight: bold; }}
    </style>
</head>
<body>
    <h1>GameVault - Catálogo de Jogos</h1>
    <div class="lista">{cards}</div>
</body>
</html>"""

    caminho_pagina = Path("jogos.html").resolve()
    with caminho_pagina.open("w", encoding="utf-8") as arquivo:
        arquivo.write(pagina)

    print(f"Página gerada com {len(jogos)} jogo(s): jogos.html")
    webbrowser.open(caminho_pagina.as_uri())
