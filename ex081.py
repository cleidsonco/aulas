lista = []
while True:
    numeros = (input("digite um numero: "))
    if numeros == "fim":
        break
    valor = int(numeros)
    lista.append(valor)
    lista.sort(reverse=True)
print(f"você digitou {len(lista)} numeros, esses numeros foram os", end=(" "))
if 5 in lista:
    print("possui o numero 5")
else:
    print("não possui o numero 5")
