from random import randint
ia = randint(0, 10)
acertou = False
print('-=' * 10)
print('pense em um numero')
print('-=' * 10)
erro = 0
while not acertou:
    print('-=' * 10)
    jogador = int(input('tente advinha: '))
    erro += 1
    if jogador == ia:
        acertou = True
    print(ia)
    if jogador < ia:
        print('tente de novo, o numero certo é mais alto')
    if jogador > ia:
        print('tente de novo, o numero certo é mais baixo')
print('você acertou o numero certo era {}'.format(ia))
print(' você tentou {}'.format(erro))
