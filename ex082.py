lista = list()
listapar = list()
listaimpar = list()
while True:
    numeros = input("digite um numero: ")
    if numeros == "fim":
        break
    numeros = int(numeros)
    lista.append(numeros)
    if numeros % 2 == 0:
        listapar.append(numeros)
    else:
        listaimpar.append(numeros)
print(listapar)
print(listaimpar)
print(lista)
print(f'''a primeira lista {listapar} é formada por numeros pares e a segunda lista {listaimpar} 
        é formada por impars e
        o total é {sorted(lista)}''')
