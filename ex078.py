lista = []
max = 0
men = 0
for c in range(0, 5):
    lista.append(int(input(f"escolha um valor para posição {c} ")))
    if c == 0:
        max = men = lista[c]
    else:
        if lista[c] > max:
            max = lista[c]
        if lista[c] < men:
            men = lista[c]
print(f"Os valores que você escolheu foram {lista}")
print(f"o menor valor foi {men} e sua posição foi ", end='')
for i, v in enumerate(lista):
    if v == men:
        print(f"{i}")
print(f"o maior valor foi {max} e sua posição foi ", end='')
for i, v in enumerate(lista):
    if v == max:
        print(f"{i}")
