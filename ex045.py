from random import randint
n = input('diga seu nome:')
item = ('pedra', 'papel', 'tesoura')
pc = randint(0, 2)

print('''escolha uma das opções:
[0] pedra
[1] papel
[2] tesoura''')

jogador = int(input('qual é sua jogada? '))

print('-=' * 11)
print('você jogou {}'.format(item[jogador]))
print('o pc jogou {}'.format(item[pc]))
print('-=' * 11)

if jogador == 1 and pc == 0:
    print('{} você ganhou!!!'.format(n))
    print('-=' * 11)
elif jogador == 0 and pc == 2:
    print('{} você ganhou!!!'.format(n))
    print('-=' * 11)
elif jogador == 2 and pc == 1:
    print('{} você ganhou!!!'.format(n))
    print('-=' * 11)
elif jogador == pc:
    print('empate!!!')
    print('-=' * 11)
elif pc == 0 and jogador == 2:
    print('{} você perdeu, boa sorte na próxima'.format(n))
    print('-=' * 11)
elif pc == 2 and jogador == 1:
    print('{} você perdeu, boa sorte na próxima'.format(n))
    print('-=' * 11)
elif pc == 1 and jogador == 0:
    print('{} você perdeu, boa sorte na próxima'.format(n))
    print('-=' * 11)
