from datetime import date
nasc = int(input('Em que ano você nasceu ?: '))
atual = date.today().year
idade = atual - nasc
print('Você nasceu em {}, agora em {} completa {} anos de idade'.format(nasc, atual, atual - nasc))
if idade > 18:
    print('Você tinha que ter se alistado com 18 anos, seu alistamento está atrasado em {} ano(s)'.format(idade - 18))
elif idade == 18:
    print('Você já tem 18 anos, está na hora de se alistar')
else:
    print('Você tem {} anos, falta {} ano(s) para completar 18 e se alistar'.format(idade, 18 - idade))
