from ex115m.menu1.inter import *
from ex115m.menu1.arqv import *

arq = 'cursoemvideo.txt'

if not arqexiste(arq):
    criar(arq)

cab('SISTEMA 1')
while True:
    r = menu(['cadastra pessoa', 'vizualizar cadastro', 'finalizar'])
    if r == 1:
        cab('NOVO CADASTRO:')
        nome = input('LEIA O NOME: ')
        idade = leiaint('LEIA A IDADE: ')
        cadastrar(arq, nome, idade)
    elif r == 2:
        ler(arq)

    elif r == 3:
        print('Até logo.')
        break
    else:
        print('ERRO! TENTE NOVAMENTE!')
