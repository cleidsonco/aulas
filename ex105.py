def notas(*n, sit=False):
    '''
    ver os negocios ai quem é maior menor media situação e pa
    :param n: tudo
    :param sit: op, como é que tá
    :return: negocio de cima
    '''
    r = {}
    r['total'] = len(n)
    r['maior'] = max(n)
    r['menor'] = min(n)
    r['media'] = sum(n)/len(n)
    if sit:
        if r['media'] >= 7:
            r['situação'] = 'BOA'
        elif r['media'] >= 5:
            r['situação'] = 'RAZOAVEL'
        else:
            r['situação'] = 'RUIM'
    return r


resp = notas(5.5, 7.5, 9, 8.5, sit=True)

print(resp)
