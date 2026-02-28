from random import randint
v = 0
while True:
    j = int(input('escolha um numero: '))
    pc = randint(0, 10+1)
    t = j + pc
    pi = ' '
    while pi not in 'PI':
        pi = str(input('Par ou Impar [P/I] ')).upper()
    print(f'você jogou {j} e o pc jogou {pc} e deu {t}', end=' ')
    print('deu par ' if t % 2 == 0 else 'deu impar')
    if pi == 'P':
        if t % 2 == 0:
            print('você venceu!')
            v += 1
        else:
            print('você perdeu')
            break
    elif pi == 'I':
        if t % 2 == 1:
            print('você venceu!')
            v += 1
        else:
            print('você perdeu')
            break
    print('vamos joga novamente')
print(f'você ganhou {v} vezes')
