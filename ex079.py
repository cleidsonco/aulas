lista = []
while True:
    inicio = (input(f"digite os numeros para lista (fim, para parar {len(lista) + 1}°): "))
    if inicio == "fim":
        break
    duplo = int(inicio)
    if duplo not in lista:
        lista.append(duplo)
    else:
        print("os numeros duplicados não serão adcionado")
print(f'sua lista tem esses numeros: {sorted(lista)} e você digitou {len(lista)}° de numeros')
