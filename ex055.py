maior = 0
menor = float('inf')
for p in range(1, 6):
    peso = float(input('o peso da {}° pessoa: '.format(p)))
    if peso == 1:
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso
print('o maior peso foi de {:.1f} kg'.format(maior))
print('o menor peso foi de {:.1f} kg'.format(menor))
