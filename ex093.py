av = {'jogador': input('nome do jogador: '),
  'partidas': int(input('quantas partidas jogou: '))}
gols = []
if av['partidas'] > 0:
    for c in range(av['partidas']):
        gols.append(int(input(f'quantos gols na {c+1}° partida: ')))
av['gols'] = gols
av['total'] = sum(av['gols'])

print(f"o jogador {av['jogador']} jogou {av['partidas']} partidas fez {av['gols']}"
      f" gols por partida e o total de gols foi de {av['total']}")
for k, v in av.items():
        print(f"o {k} tem o valor {v} ")
for n, k in enumerate(av['gols']):
    print(f' na partida {n+1} fez {k} gols')
