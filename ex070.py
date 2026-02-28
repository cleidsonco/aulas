total = cont = bar = co = 0
while True:
    produto = str(input('Nome do produto: '))
    preco = float(input('Preço do produto: '))
    co += 1
    continuar = str(input('Deseja Colocar mais algum produto? [S/N]')).upper()
    total += preco
    if preco >= 1000:
        cont += 1
    if co == 1:
        bar = preco
    else:
        if preco < bar:
            bar = preco
    if continuar == 'N':
        break
print(f'você gastou no total {total:.2f}R$ tem {cont} produtos acima de mil reais, o produto mais barato custa {bar}')
