from ex112m.utilidadesCeV import moeda
from ex112m.utilidadesCeV import dados
p = dados.leiad('Digite um valor R$: ')

moeda.resumo(p, 20, 12)
