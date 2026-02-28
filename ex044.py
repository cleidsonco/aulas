pp = float(input('qual é o preço do produto? '))
print('''qual é a forma de pagamento? 
      [1] a vista.
      [2] Debito
      [3] 2x no cartão
      [4] 3x ou mais no cartão''')
fp = int(input('qual numero? '))
p = input('nome do produto? ')
if fp == 1:
    d = pp - (pp * 10/100)
    print('Seu/Sua {} custa {:.2f}R$ seu pagamento foi a vista então você vai paga {:.2f}R$ com 10% de desconto'
          .format(p, pp, d))
if fp == 2:
    d2 = pp - (pp * 5 / 100)
    print('Seu/Sua {} custa {:.2f}R$ seu pagamento foi Debito então você vai paga {:.2f}R$ com 5% de desconto'
          .format(p, pp, d2))
if fp == 3:
    pcx2 = pp/2
    print('''você comprou um/uma {} seu pagamento foi 2x no cartão então você vai paga 
          {:.2f}R$ em duas parcelas de {:.2f}R$.'''.format(p, pp, pcx2))
if fp == 4:
    p2 = int(input('quantas parcelas '))
    pf = pp + (pp * 20/100)
    pc = (pf / p2)
    print('''Seu/Sua {} custa {:.2f}R$ seu pagamento foi {}x no cartão então você vai 
paga parcelas de {:.2f}R$ com juros de 20%, ficndo por {:.2f}R$'''.format(p, pp, p2, pc, pf))
