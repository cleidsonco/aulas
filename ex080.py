valor = []
for c in range(0, 5):
    numeros = (int(input("digite um valor: ")))
    if c == 0 or numeros > valor[-1]:
        valor.append(numeros)
        print("numero inserido ao fim")
    else:
        pos = 0
        while pos < len(valor):
            if numeros <= valor[pos]:
                valor.insert(pos, numeros)
                print(f"adcionado a posição {pos} ")
                break
            pos += 1
print(f"{valor}")
