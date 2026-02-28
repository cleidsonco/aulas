def ficha():
    jogador = input('O nome do jogador: ')
    if jogador == '':
        jogador = 'deconhecido'
    gols = str(input('Qunatos gols {jogador} fez: '))
    if gols.isnumeric():
        gols = int(gols)
    else:
        gols = 'deconhecido'
    print(f'O JOGAGADOR {jogador} FEZ UM TOTAL DE {gols} GOLS')


ficha()
