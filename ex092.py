cadastro = {
            'trabalhador': input("qual é seu nome? ")
            ,'ano': int(input("em que ano você nasceu? "))
            ,'ctps': int(input("numero da carteira de trabalho, 0 se não tiver: "))
}
if cadastro['ctps'] != 0:
    cadastro['contrato'] = int(input("ano de contratação: "))
    cadastro['salario'] = float(input("salario: "))
    print(cadastro['trabalhador'], 2025 - cadastro['ano'], cadastro['ctps'])
    cadastro['ap'] = (2025 - cadastro['ano']) + (cadastro ['contrato'] + 45) - 2025

    print(f'''nome do trabalhador: {cadastro['trabalhador']}.
              idade:{2025 - cadastro['ano']}
              ano de contratção{cadastro['contrato']} 
              salario:{cadastro['salario']}
              aposentadoria:{cadastro['ap']}     
          ''')
else:
    print(f'''{cadastro['trabalhador']}
          idade: {2025 - cadastro['ano']}
          valor da carteira: {cadastro['ctps']}
          ''')
