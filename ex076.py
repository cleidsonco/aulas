np = ('lapis', 2,
      'cardeno', 68,
      'caneta', 2,
      'mochila', 87,
      'papel orficio', 10,
      'cardeno de desenho', 35)
for l in range(0, len(np)):
    if l % 2 == 0:
        print(f'{np[l]:.<30}', end='')
    else:
        print(f'R${np[l]:>} ')
