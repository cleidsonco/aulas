from random import randint
from time import sleep
mega = []
new = []
jogo = int(input("quantos jogos você quer?: "))
if jogo >= 20:
    print("jogos demaias!")
else:
    print("-=" * 5, "palpiltes de jogos",  "=-" * 5)
    print(f"sorteando {jogo}° jogos")
    tot = 1

    while tot <= jogo:
        cont = 0
        while True:
            aleatorio = randint(1, 60)
            if aleatorio not in mega:
                mega.append(aleatorio)
                cont += 1
            if cont >= 6:
                break
        mega.sort()
        new.append(mega[:])
        mega.clear()
        tot += 1
    for i, l in enumerate(new):
        sleep(1)
        print(l)
