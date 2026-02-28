par = []
impar = []
numero = []
for c in range(0, 7):
    numeros = int(input("digite um numero: "))
    numero.append(numeros)
    if numeros % 2 == 0:
        par.append(numeros)
    else:
        impar.append(numeros)

print(f"você digitou {numero}")
print(f"separados em par e impar crescente {sorted(par)}", end="")
print(f" | {sorted(impar)}")
