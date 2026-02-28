def voto(ano):
    from datetime import date
    atual = date.today().year
    idade = atual - ano
    if idade < 16:
        return f'com {idade} o voto é NEGADO'
    elif 16 <= idade < 18 or idade >= 65:
        return f'com {idade} o voto é OPCIONAL'
    else:
        return f'com {idade} o voto é OBRIGATORIO'


a = int(input('seu ano de nascimento? '))
print(voto(a))
