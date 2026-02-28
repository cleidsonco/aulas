from datetime import date
a = date.today().year
tota = 0
tote = 0
for ano in range(1, 7+1):
    n = int(input('qual ano a {}ª nasceu?'.format(ano)))
    i = a - n
    if i >= 18:
        tota += 1
    else:
        tote += 1
print('ao todo temos {} pessoas de maior'.format(tota))
print('ao todo temos {} pessoas de menor'.format(tote))
