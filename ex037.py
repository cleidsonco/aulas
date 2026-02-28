n = int(input('escolha um numero '))
print('''escolha umas das bases para conversão:
[1] converter para binario
[2] converter para octal
[3] converter para hexadecimal''')
op = int(input('escolha uma das opções '))
if op == 1:
    print('o {} foi convertido em {}'.format(n, bin(n)[2:]))
elif op == 2:
    print('o {} foi convertido em {}'.format(n, oct(n)[2:]))
elif op == 3:
    print('o {} foi convertido em {}'.format(n, hex(n)[2:]))
else:
    print('opção invalida tente novamente')
