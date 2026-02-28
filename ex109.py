import ex109m
p = float(input('Digite um valor R$: '))
print(f'o valor {ex109m.moeda(p)} tem o dobro: {ex109m.dobro(p, True)}')
print(f'o valor {ex109m.moeda(p)} tem a metade: {ex109m.metade(p, True)}')
print(f'o valor {ex109m.moeda(p)} tem o aumentor de 10%: {ex109m.aumentar(p, 10, True)}')
print(f'o valor {ex109m.moeda(p)} tem a diminuição de 20%: {ex109m.diminuir(p, 20, True)}')
