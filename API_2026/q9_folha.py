def main():
    while True:
        try:
            qtd_funcionarios = int(input('Quantidade de funcionários: '))
            break
        except ValueError:
            print('Digite um número inteiro válido!')

    total_folha = 0
    maior_salario = 0
    menor_salario = 0

    for i in range(qtd_funcionarios):
        while True:
            try:
                nome = input('Nome: ').strip().upper()
                salario_bruto = float(input('Salário Bruto: '))
                qtd_hora_extra = int(input('Quantidade de Horas Extras no mês: '))
                break
            except:
                print('Valores inválidos! Digite novamente')

        valor_hora_extra =  ((salario_bruto / 220) * 1.5) * qtd_hora_extra
        desconto_inss = salario_bruto * (11/100)
        salario_liq = calculo_salario(salario_bruto, valor_hora_extra, desconto_inss)
        saida(nome, salario_bruto, valor_hora_extra, qtd_hora_extra, desconto_inss, salario_liq)

        total_folha += salario_liq

        if i == 0:
            maior_salario = salario_liq
            menor_salario = salario_liq
        else:
            if salario_liq > maior_salario:
                maior_salario = salario_liq
            if salario_liq < menor_salario:
                menor_salario = salario_liq
    
    resumo_final(total_folha, maior_salario, menor_salario)

def calculo_salario(salario, valor_hora, inss):
    if salario > 2000:
        desconto_refeicao = 150
    else:
        desconto_refeicao = 0
    
    salario_liquido = salario + valor_hora - inss - desconto_refeicao

    return salario_liquido

def saida(nome, salario, hora_extra, qtd_hora_extra, inss, salario_liq):
    tela = f'''
    --- EXTRATO: {nome} ---
    Salário Bruto: R$ {salario:.2f}
    Horas Extras: R$ {hora_extra:.2f} ({qtd_hora_extra}h)
    INSS: R$ {inss:.2f}
    Vale Refeição: R$ 150,00
    Salário Líquido: R$ {salario_liq:.2f}
    ---
    '''
    print(tela)


def resumo_final(total_folha, maior_salario, menor_salario):
    tela = f'''
    === RESUMO GERAL DA FOLHA ===
    Maior salário líquido pago: R$ {maior_salario:.2f}
    Menor salário líquido pago: R$ {menor_salario:.2f}
    Total gasto pela empresa: R$ {total_folha:.2f}
    ============================='''
    print(tela)


main()