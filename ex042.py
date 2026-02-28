ps1 = int(input("primeiro segmento? "))
ps2 = int(input("segundo segmento "))
ps3 = int(input("terceiro segmento "))
if ps1 < ps2 + ps3 and ps2 < ps1 + ps3 and ps3 < ps1+ ps2:
    print("Os segmentos acicma podem se torna um triangulo ", end="")
    if ps1 == ps2 == ps3:
        print("equilatero")
    elif ps1 != ps2 != ps3 != ps1:
        print("escaleno")
    else:
        print("isosceles ")
else:
    print("Os segmentos acicma não podem se torna um triangulo ")
