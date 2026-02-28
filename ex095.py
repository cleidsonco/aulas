time = []
av = {}
while True:
    av['jogador'] = input('Nome do jogador: ')
    av['partidas'] = int(input('Quantas partidas jogou? '))
    gols = []
    if av['partidas'] > 0:
        for c in range(av['partidas']):
            gols.append(int(input(f'quantos gols na {c + 1}° partida: ')))
    av['gols'] = gols
    av['total'] = sum(av['gols'])
    time.append(av.copy())
    para = input("precisa adcionar mais alguem?[S/N] ").upper()
    if para in 'N':
        break
    while para not in ("S", "N"):
        print("digite apenas S adcionar ou N para terminar")
        para = input("precisa adcionar mais alguem?[S/N] ").upper()
        if para in 'N':
            break
print("-=" * 30)
print('cod', end='')
for i in av.keys():
    print(f'{i:<15}', end='')
print()
print("-=" * 30)
for j, k in enumerate(time):
    print(f"{j:>3}", end='')
    for d in k.values():
        print(f"{str(d):<15}", end='')
    print()
print("-=" * 30)
while True:
    busca = int(input('digite o numero do jogador que você quer: 999 você parar '))
    if busca == 999:
        break
    if busca >= len(time):
        print(f'ERRO, O {busca} não existe!')
    else:
        print(f"levantamento do jogador {time[busca] ['jogador']}")
        for i, g in enumerate(time[busca] ['gols']):
            print(f"    no jogo {i+1} fez {g} gols")
print('FIM DO PROGRAMAR')
