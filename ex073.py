time = ('flamengo', 'botafogo', 'palmeiras', 'aletico', 'bahia', 'cruzeiro', 'são paulo', 'bragantino',
        'intenarcional', 'atletico mg', 'juventude', 'fortaleza', 'cuiaba', 'criciuma', 'vicitoria',
        'atletico go', 'vasco da gama', 'corithians', 'gremio', 'fluminense')
print('-=-='* 10, 'todos os time por colocação', '-=-='* 10)
print(f'{time}')

print('-=-='* 10, 'cinco primeiros', '-=-='* 10)
print(time[0:4+1])

print('-=-='* 10, 'rebaxamento', '-=-='* 10)
print(time[-4:])

print('-=-='* 10, 'time por ordem alfabetica', '-=-='* 10)
print(sorted(time))
print('-=-='* 10, 'opostos', '-=-='* 10)
print(f'o {time[4]} esta na {time.index("bahia")+1}° e o {time[14]} esta na {time.index("vicitoria")+1}°', end=' ')
print('um esta na porta dos melhores e outro na porta dos piores')
