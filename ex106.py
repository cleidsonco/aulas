cores = ('\033[0;30;41m', #vermelho
         '\033[0;30;44m', #azul
         '\033[7;30m' #branco

)


def ajuda(com):
    titulo(f'ACESSANDO O COMANDO: \'{com}\'', 1)
    help(com)


def titulo(msg, cor=0):
    tam = len(msg)
    print(cores[cor], end='')
    print('~' * tam)
    print(f' {msg} ')
    print('~' * tam)
    print(cores[2], end='')

comando = ''
while True:
    titulo('SISTEMA DE AJUDA!', 1)
    comando = input('biblioteca ou função: ')
    if comando.upper() == 'FIM':
        break
    else:
        ajuda(comando)

titulo('ATÉ LOGO!', 0)
