def computador_escolhe_jogada(n, m):
    jogada = n % (m + 1)
    if jogada == 0:
        return m
    return jogada


def usuario_escolhe_jogada(n, m):
    jogada = int(input("Quantas peças você vai tirar? "))
    while jogada < 1 or jogada > m or jogada > n:
        print("\nOops! Jogada inválida! Tente de novo.\n")
        jogada = int(input("Quantas peças você vai tirar? "))
    return jogada


def partida():
    n = int(input("Quantas peças? "))
    m = int(input("Limite de peças por jogada? "))

    if n % (m + 1) != 0:
        print("\nComputador começa!\n")
        vez_do_computador = True
    else:
        print("\nVocê começa!\n")
        vez_do_computador = False

    while n > 0:
        if vez_do_computador:
            jogada = computador_escolhe_jogada(n, m)
            n -= jogada
            if jogada == 1:
                print("O computador tirou uma peça.")
            else:
                print(f"O computador tirou {jogada} peças.")
            vez_do_computador = False
        else:
            jogada = usuario_escolhe_jogada(n, m)
            n -= jogada
            if jogada == 1:
                print("Você tirou uma peça.")
            else:
                print(f"Você tirou {jogada} peças.")
            vez_do_computador = True

        if n > 0:
            if n == 1:
                print("Agora resta apenas uma peça no tabuleiro.\n")
            else:
                print(f"Agora restam {n} peças no tabuleiro.\n")

    if not vez_do_computador:
        print("Fim do jogo! O computador ganhou!")
        return "computador"
    else:
        print("Fim do jogo! Você ganhou!")
        return "usuario"


def campeonato():
    placar_usuario = 0
    placar_computador = 0

    for rodada in range(1, 4):
        print(f"\n**** Rodada {rodada} ****\n")
        vencedor = partida()
        if vencedor == "computador":
            placar_computador += 1
        else:
            placar_usuario += 1

    print("\n**** Final do campeonato! ****\n")
    print(f"Placar: Você {placar_usuario} X {placar_computador} Computador")


def main():
    print("Bem-vindo ao jogo do NIM! Escolha:\n")
    print("1 - para jogar uma partida isolada")
    opcao = int(input("2 - para jogar um campeonato "))

    if opcao == 1:
        print("\nVocê escolheu uma partida isolada!\n")
        partida()
    elif opcao == 2:
        print("\nVocê escolheu um campeonato!\n")
        campeonato()


# Inicia o jogo
main()