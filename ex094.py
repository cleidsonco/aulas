pessoas = []

soma = media = 0
while True:
    pessoa = {}
    nome = input("qual seu nome: ")
    idade = int(input("qual é sua idade: "))
    sexo = input("qual é seu sexo [M/F]:").upper()
    while sexo not in ("F","M"):
        print("digite apenas M para masculino ou F para feminino")
        sexo = input("qual é seu sexo [M/F]:").upper()
    pessoa['nome'] = nome
    pessoa['idade'] = idade
    soma += pessoa['idade']
    pessoa['sexo'] = sexo

    pessoas.append(pessoa)
    media = soma/len(pessoas)
    para = input("precisa adcionar mais alguem?[S/N] ").upper()
    if para in 'N':
        break
    while para not in ("S", "N"):
        print("digite apenas S adcionar ou N para terminar")
        para = input("precisa adcionar mais alguem?[S/N] ").upper()
        if para in 'N':
            break
print(f"você adcionou:{pessoas}")
print(f"Ao todo são {len(pessoas)} pessoas cadastradas")
print(f"media de idade das pessoas cadastradas foi: {media:5.1f} anos")
print("As mulheres adcionadas foram: ", end=' , ')
for p in pessoas:
    if p['sexo'] == 'F':
        print(f"{p['nome']}")
    print()
print("pessoas acima da media: ", end=' , ')
for m in pessoas:
    if m['idade'] > media:
        print(f"{m['nome']}")
