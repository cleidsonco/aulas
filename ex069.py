h = m = co = 0
while True:
    i = int(input('qual é sua idade? '))
    s = str(input('qual é o seu sexo [M/F]')).upper()
    c = str(input('continuar? [S/N] ')).upper()
    if c == 'N':
        break
    if i >= 18:
        co += 1
    if s == 'M':
        h += 1
    if s == 'F' and i < 20:
        m += 1
print(f'de acordo com as infomações tem {co} pessoas com mais de 18 anos')
print(f'tem {h+1} homens registrados')
print(f'e {m} mulheres com menos de 20 anos')
