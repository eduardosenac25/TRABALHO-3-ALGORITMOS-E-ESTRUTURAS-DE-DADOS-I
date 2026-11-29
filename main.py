from database.conexao import criar_tabela

from crud.inserir import inserir_jogo
from crud.listar import listar_jogos
from crud.consultar import consultar_jogo
from crud.atualizar import atualizar_jogo
from crud.excluir import excluir_jogo
from features.pesquisar import pesquisar_jogos
from features.grafico import gerar_grafico
from features.pagina import gerar_pagina
from features.backup import gerar_backup

criar_tabela()

while True:
    print("\n==========< GAMEVAULT - CONTROLE DE JOGOS >==========")
    print("1. Inserir jogo")
    print("2. Listar jogos")
    print("3. Consultar jogo")
    print("4. Atualizar jogo")
    print("5. Excluir jogo")
    print("6. Pesquisa avançada")
    print("7. Gráfico comparativo")
    print("8. Gerar página Web")
    print("9. Gerar backup (CSV/JSON)")
    print("10. Sair")
    print("======================================================")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        inserir_jogo()
    elif opcao == 2:
        listar_jogos()
    elif opcao == 3:
        consultar_jogo()
    elif opcao == 4:
        atualizar_jogo()
    elif opcao == 5:
        excluir_jogo()
    elif opcao == 6:
        pesquisar_jogos()
    elif opcao == 7:
        gerar_grafico()
    elif opcao == 8:
        gerar_pagina()
    elif opcao == 9:
        gerar_backup()
    elif opcao == 10:
        print("\nFim do Programa...")
        break
    else:
        print("\nOpção inválida!")
