pessoas = []
registro = []
pesado = leve = 0

while True:
    pessoas.append(str(input("cadastre o nome: ")))
    pessoas.append(float(input("cadastre o peso: ")))
    if len(registro) == 0:
        pesado = leve = pessoas[1]
    else:
        if pessoas[1] > pesado:
            pesado = pessoas[1]
        if pessoas[1] < leve:
            leve = pessoas[1]

    registro.append(pessoas[:])
    pessoas.clear()
    pare = str(input("continuar[S/N]? "))
    if pare in "Nn":
        break

print(f" total de pessoas é {len(registro)}")
print(f" as mais pesadas foram ", end="")
for pessoa in registro:
    if pessoa[1] == pesado:
        print(pessoa)
print(f" as mais leves foram ", end="")
for pessoa in registro:
    if pessoa[1] == leve:
        print(pessoa)
