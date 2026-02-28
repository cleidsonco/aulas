import emoji
print('-='*20)
print(emoji.emojize('Criando um triangulo  :upwards_button: '))
print('-='*20)
t1 = float(input('qual o tamanho do lado direito você que no seu triangulo '))
t2 = float(input('qual o tamanho lado esquerdo você que no seu triangulo '))
t3 = float(input('qual o tamanho lado de baixo você que no seu triangulo '))
if t1 < t2 + t3 and t2 < t1 + t3 and t3 < t1 + t2:
    print('os numeros dgitads formam um triangulo')
else:
    print('os numeros acima não formam um triangulo')
