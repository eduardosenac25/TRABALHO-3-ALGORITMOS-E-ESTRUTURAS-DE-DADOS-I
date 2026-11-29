#!/usr/bin/env python3
"""Script para popular o banco com 30 jogos da atualidade"""
from database.conexao import conectar

jogos = [
    # (titulo, genero, plataforma, ano, nota, preco, foto_url)
    ("Elden Ring", "RPG / Soulslike", "PS5 / PC / Xbox", 2022, 9.7, 299.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/1245620/header.jpg"),
    ("Baldur's Gate 3", "RPG / Estratégia", "PS5 / PC / Xbox", 2023, 9.8, 299.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/1086940/header.jpg"),
    ("The Legend of Zelda: Tears of the Kingdom", "Ação / Aventura", "Switch", 2023, 9.9, 349.90,
     "https://assets.nintendo.com/image/upload/c_fill,w_1200/q_auto:best/f_jpg/dpr_2.0/ncom/software/switch/70010000063714/276a412988e07c4d55a2996c6d38abb408b464413b2dfeb44d2aa460b9f622e1"),
    ("Alan Wake 2", "Terror / Ação", "PS5 / PC / Xbox", 2023, 9.3, 299.90,
     "https://cdn2.unrealengine.com/egs-alanwake2-remedyentertainment-g1a-00-1920x1080-9522120a7933.jpg"),
    ("Cyberpunk 2077: Phantom Liberty", "RPG / Ação", "PS5 / PC / Xbox", 2023, 9.1, 199.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/2138330/header.jpg"),
    ("Starfield", "RPG / Exploração", "PC / Xbox", 2023, 8.5, 349.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/1716740/header.jpg"),
    ("Marvel's Spider-Man 2", "Ação / Aventura", "PS5", 2023, 9.4, 349.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/2651280/header.jpg"),
    ("Resident Evil 4 Remake", "Terror / Ação", "PS5 / PC / Xbox", 2023, 9.6, 299.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/2050650/header.jpg"),
    ("Hogwarts Legacy", "RPG / Mundo Aberto", "PS5 / PC / Xbox / Switch", 2023, 8.8, 299.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/990080/header.jpg"),
    ("God of War Ragnarök", "Ação / Aventura", "PS5 / PC", 2022, 9.7, 299.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/2322010/header.jpg"),
    ("Final Fantasy XVI", "RPG / Ação", "PS5 / PC", 2023, 9.0, 349.90,
     "https://howlongtobeat.com/games/83152_Final_Fantasy_XVI.jpg"),
    ("Diablo IV", "RPG / Hack and Slash", "PS5 / PC / Xbox", 2023, 8.7, 349.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/2344520/header.jpg"),
    ("Street Fighter 6", "Luta", "PS5 / PC / Xbox", 2023, 9.2, 299.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/1364780/header.jpg"),
    ("Armored Core VI: Fires of Rubicon", "Ação / Mecha", "PS5 / PC / Xbox", 2023, 8.9, 299.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/1888160/header.jpg"),
    ("Lies of P", "Soulslike / Ação", "PS5 / PC / Xbox", 2023, 9.0, 249.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/1627720/header.jpg"),
    ("Sea of Stars", "RPG / Turnos", "PS5 / PC / Xbox / Switch", 2023, 9.3, 149.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/1244090/header.jpg"),
    ("Dave the Diver", "Aventura / Simulação", "PS5 / PC / Switch", 2023, 9.1, 99.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/1868140/header.jpg"),
    ("Cocoon", "Puzzle / Aventura", "PS5 / PC / Xbox / Switch", 2023, 9.0, 100.00,
     "https://m.media-amazon.com/images/S/pv-target-images/a232a0e2c648bd099f8062b08754ade64cd9f439ff63cd0db5c9f5d10d6b0100.jpg"),
    ("Dead Space Remake", "Terror / Ação", "PS5 / PC / Xbox", 2023, 9.2, 299.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/1693980/header.jpg"),
    ("Metroid Dread", "Metroidvania / Ação", "Switch", 2021, 9.4, 299.90,
     "https://assets.nintendo.com/image/upload/c_fill,w_1200/q_auto:best/f_jpg/dpr_2.0/ncom/software/switch/70010000042924/c83090200201f310328365184239d14046841606024112202145940325352059"),
    ("Xenoblade Chronicles 3", "RPG / Mundo Aberto", "Switch", 2022, 9.5, 299.90,
     "https://assets.nintendo.com/image/upload/c_fill,w_1200/q_auto:best/f_jpg/dpr_2.0/ncom/software/switch/70010000053336/e933b48650b33b355e9cf2583da5c94b77180e40fb02d050041083dd62f4df39"),
    ("Persona 5 Royal", "RPG / Social Sim", "PS5 / PC / Xbox / Switch", 2022, 9.8, 249.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/1687950/header.jpg"),
    ("Monster Hunter Rise: Sunbreak", "Ação / RPG", "PS5 / PC / Xbox / Switch", 2022, 9.3, 199.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/1880360/header.jpg"),
    ("Horizon Forbidden West: Burning Shores", "Ação / RPG", "PS5 / PC", 2023, 9.0, 99.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/2420110/header.jpg"),
    ("Assassin's Creed Mirage", "Ação / Stealth", "PS5 / PC / Xbox", 2023, 8.5, 250.00,
     "https://image.api.playstation.com/vulcan/ap/rnd/202208/1718/NFf86jgU4AeVYgJBEoEKBpxW.jpg"),
    ("Hi-Fi Rush", "Ação / Ritmo", "PS5 / PC / Xbox", 2023, 9.1, 149.90,
     "https://xboxwire.thesourcemediaassets.com/sites/8/2023/01/Hibiki-News-Hero-Image-0ecfcbf692cda91c1120.jpg"),
    ("Remnant 2", "Tiro / Soulslike", "PS5 / PC / Xbox", 2023, 8.8, 249.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/1282100/header.jpg"),
    ("Baldur's Gate: Dark Alliance", "RPG / Ação", "PS5 / PC / Xbox / Switch", 2021, 7.5, 100.00,
     "https://m.media-amazon.com/images/M/MV5BNzM0MjgzNGYtYTkxYS00NjI0LTgzMGQtZjZkNDcwMzUwMzgxXkEyXkFqcGc@._V1_.jpg"),
    ("The Witcher 3: Next Gen Update", "RPG / Mundo Aberto", "PS5 / PC / Xbox", 2022, 9.9, 199.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/292030/header.jpg"),
    ("Hades", "Roguelike / Ação", "PS5 / PC / Xbox / Switch", 2020, 9.6, 99.90,
     "https://cdn.akamai.steamstatic.com/steam/apps/1145360/header.jpg"),
]

def popular():
    conexao = conectar()
    cursor = conexao.cursor()

    # Limpar tabela primeiro (opcional)
    cursor.execute("DELETE FROM jogos")
    conexao.commit()
    print("Tabela limpa.")

    sql = """
    INSERT INTO jogos (titulo, genero, plataforma, ano, nota, preco, foto_url)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    for jogo in jogos:
        cursor.execute(sql, jogo)
        print(f"Inserido: {jogo[0]}")

    conexao.commit()
    cursor.close()
    conexao.close()
    print(f"\n{len(jogos)} jogos inseridos com sucesso!")

if __name__ == "__main__":
    popular()