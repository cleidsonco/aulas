n = (int(input('escrava um numero de 0 a 10 ')),
     int(input('escrava um numero de 0 a 10 ')),
     int(input('escrava um numero de 0 a 10 ')),
     int(input('escrava um numero de 0 a 10 ')))
print(f'os numeros digitados foram {n}')
print(f'o numero 9 apareceu {n.count(9)} vezes')
if 3 in n:
    print(f'o numero 3 foi colocado na posição {n.index(3)+1}°')
else:
    print(f'não foi digitado nenhum numero 3 em {n}')
print('os numeros pares são: ', end='')
for num in n:
    if num % 2 == 0:
        print(f'{num}', end=' ')
