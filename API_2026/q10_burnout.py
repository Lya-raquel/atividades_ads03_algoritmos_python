def main():
    while True:
        try:
            qtd_respondentes = int(input('Quantidade de respondentes: '))
            if qtd_respondentes > 0:
                break
            else:
                print('Digite um número maior que zero!')
        except ValueError:
            print('Digite um número inteiro válido!')

    maior_exaustao_valor = -1   
    maior_exaustao_nome = ''
    menor_realizacao_valor = 7  
    menor_realizacao_nome = ''
    soma_geral_burnout = 0

    for i in range(qtd_respondentes):
        nome = input('Nome: ').strip().upper()
        p1, p2, p3, p4, p5, p6, p7, p8, p9 = obter_respostas()
        soma_geral_burnout += (p1 + p2 + p3 + p4 + p5 + p6)
        exaustao, despersonalizacao, realizacao = calcular_escores(p1, p2, p3, p4, p5, p6, p7, p8, p9)
        class_ex = classificar_dimensao(exaustao, "negativa")
        class_des = classificar_dimensao(despersonalizacao, "negativa")
        class_rea = classificar_dimensao(realizacao, "positiva")
        exibir_laudo(nome, exaustao, class_ex, despersonalizacao, class_des, realizacao, class_rea)

        if exaustao > maior_exaustao_valor:
            maior_exaustao_valor = exaustao
            maior_exaustao_nome = nome
            
        if realizacao < menor_realizacao_valor:
            menor_realizacao_valor = realizacao
            menor_realizacao_nome = nome

        total_respostas_burnout = qtd_respondentes * 6  
        media_geral = soma_geral_burnout / total_respostas_burnout

        exibir_resumo(qtd_respondentes, maior_exaustao_nome, maior_exaustao_valor, menor_realizacao_nome, menor_realizacao_valor, media_geral)

def obter_respostas():
    print('Rsponda as perguntas a seguir com um número da escala 0 a 6:')
    print('''
    0 = Nunca 
    1 = Raramente 
    2 = Às vezes 
    3 = Regularmente
    4 = Frequentemente 
    5 = Quase sempre 
    6 = Sempre
    ''')

    # dimensao 1
    pergunta1 = validar_resposta('1. Sinto-me emocionalmente esgotado(a) pelos meus estudos/trabalho. ')
    pergunta2 = validar_resposta('2. Sinto-me esgotado(a) ao final de um dia de estudos/trabalho. ')
    pergunta3 = validar_resposta('3. Acordar de manhã e ter que enfrentar mais um dia me causa cansaço. ')

    # dimensao 2
    pergunta4 = validar_resposta('4. Sinto que me tornei mais indiferente com as pessoas ao meu redor. ')
    pergunta5 = validar_resposta('5. Tenho me preocupado menos com o impacto do meu trabalho/estudo nas pessoas. ')
    pergunta6 = validar_resposta('6. Sinto que as pessoas ao meu redor me culpam por alguns dos seus problemas. ')

    # dimensao 3
    pergunta7 = validar_resposta('7. Consigo lidar eficazmente com os problemas que surgem no meu dia a dia. ')
    pergunta8 = validar_resposta('8. Sinto que estou tendo uma influência positiva na vida das pessoas. ')
    pergunta9 = validar_resposta('9. Sinto-me estimulado(a) após trabalhar ou estudar com outras pessoas. ')
        
    return pergunta1, pergunta2, pergunta3, pergunta4, pergunta5, pergunta6, pergunta7, pergunta8, pergunta9

def validar_resposta(texto_pergunta):
    while True:
        try:
            valor = int(input(texto_pergunta))
            if 0 <= valor <= 6:
                return valor 
            else:
                print('Erro: A resposta deve ser um número entre 0 e 6!')
                
        except ValueError:
            print('Erro: Digite apenas números válidos!')


def calcular_escores(p1, p2, p3, p4, p5, p6, p7, p8, p9):
    exaustao = (p1 + p2 + p3) / 3
    despersonalizacao = (p4 + p5 + p6) / 3
    realizacao = (p7 + p8 + p9) / 3

    return exaustao, despersonalizacao, realizacao

def classificar_dimensao(escore, tipo):
    if tipo == "negativa":
        if escore <= 2.0:
            return "Baixo ✅"
        elif escore < 4.0:
            return "Moderado ⚠️"
        else:
            return "Alto 🔴"
    elif tipo == "positiva":
        if escore <= 2.0:
            return "Baixa 🔴"
        elif escore < 4.0:
            return "Moderada ⚠️"
        else:
            return "Alta ✅"

def exibir_laudo(nome, exaustao, class_ex, despersonalizacao, class_des, realizacao, class_rea):
    criticos = 0
    if "🔴" in class_ex: criticos += 1
    if "🔴" in class_des: criticos += 1
    if "🔴" in class_rea: criticos += 1

    exibir = f'''
    ========== LAUDO: {nome} ==========
    Exaustão Emocional : {exaustao:.2f} → {class_ex} 
    Despersonalização : {despersonalizacao:.2f} → {class_des} 
    Realização Pessoal : {realizacao:.2f} → {class_rea}
'''
    print(exibir)

    if criticos > 0:
        print(f"⚠️ Atenção: {criticos} dimensão(ões) em nível crítico.")
        print("Recomenda-se acompanhamento profissional.")

def exibir_resumo(qtd, maior_ex_nome, maior_ex_val, menor_rea_nome, menor_rea_val, media_geral):
    exibir = f'''
    ======= RESUMO DO ESTUDO =======
    Respondentes       : {qtd}
    Maior Exaustão     : {maior_ex_nome} ({maior_ex_val:.2f})
    Menor Realização   : {menor_rea_nome} ({menor_rea_val:.2f})
    Média Geral Burnout: {media_geral:.2f}
'''
main()