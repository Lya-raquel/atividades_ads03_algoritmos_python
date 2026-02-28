def main():
    valor_hora = float(input('Valor por hora: '))
    qtd_horas = int(input('Quantidade de horas trabalhadas no mês: '))

    salario_bruto = valor_hora * qtd_horas
    percentual_ir = calculo_percentual(salario_bruto)
    total_ir = calculo_ir(salario_bruto, percentual_ir)
    total_inss = salario_bruto * (10/100)
    total_fgts = salario_bruto * (11/100)
    total_descontos = total_ir + total_inss
    salario_liquido = salario_bruto - total_descontos
    

    exibir_tela(valor_hora, qtd_horas, salario_bruto, total_ir, percentual_ir, total_inss, total_fgts, total_descontos, salario_liquido)


def calculo_percentual(salario_bruto):
    if salario_bruto < 900:
        return 0
    elif salario_bruto < 1500:
        return 5/100
    elif salario_bruto < 2500:
        return 10/100
    else:
        return 20/100


def calculo_ir(salario_bruto, percentual_ir):
    return salario_bruto * percentual_ir

def exibir_tela(valor_horas, qtd_horas, salario_bruto, total_ir, percentual_ir, total_inss, total_fgts, total_descontos, salario_liquido):
    exibir = f'''
    Salário Bruto: ({valor_horas} * {qtd_horas})  : R$ {salario_bruto:.2f}
    (-) IR({percentual_ir*100:.0f}%)                  : R$ {total_ir:.2f}
    (-) INSS(10%)               : R$ {total_inss:.2f}
    FGTS(11%)                   : R$ {total_fgts:.2f}
    Total de descontos          : R$ {total_descontos:.2f}
    Salário Líquido             : R$ {salario_liquido:.2f}
    '''
    print(exibir)

main()