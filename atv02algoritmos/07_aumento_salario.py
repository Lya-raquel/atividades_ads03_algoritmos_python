def main():
    salario = float(input('Digite seu salário: '))

    percentual = valor_percentual(salario)
    valor_aumento = aumento(salario, percentual)
    novo_salario = valor_salario_aumentado(salario, valor_aumento)

    exibir_tela(salario, percentual, valor_aumento, novo_salario)


def valor_salario_aumentado(salario, valor_aumento):
    return salario + valor_aumento


def aumento(salario, percentual):
    return salario * percentual


def valor_percentual(entrada:float):
    if entrada < 280: 
        return 20/100
    elif entrada < 700: 
        return 15/100
    elif entrada < 1500: 
        return 10/100
    else: 
        return 5/100


def exibir_tela(salario, percentual, valor_aumento, novo_salario):
    exibir = f'''
    Seu salário antes do reajuste: R$ {salario:.2f}
    Percentual de aumento aplicado: {percentual*100:.0f}%
    Valor do aumento: R$ {valor_aumento:.2f}
    Novo valor do salário: R$ {novo_salario:.2f}
    '''
    print(exibir)


main()