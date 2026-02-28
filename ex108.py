import ex108m
p = float(input('Digite um valor R$: '))
print(f'o valor {ex108m.moeda(p)} tem o dobro: {ex108m.moeda(ex108m.dobro(p))}')
print(f'o valor {ex108m.moeda(p)} tem a metade: {ex108m.moeda(ex108m.metade(p))}')
print(f'o valor {ex108m.moeda(p)} tem o aumentor de 10%: {ex108m.moeda(ex108m.aumentar(p))}')
print(f'o valor {ex108m.moeda(p)} tem a diminuição de 20%: {ex108m.moeda(ex108m.diminuir(p))}')
