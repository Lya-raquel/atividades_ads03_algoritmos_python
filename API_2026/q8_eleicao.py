def main():
    voto0 = 0
    voto1 = 0
    voto2 = 0
    voto3 = 0
    voto4 = 0
    voto5 = 0
    total_validos = 0
    opcao = 0
    while opcao != 3:
        menu()
        opcao = int(input())
        if opcao == 1:
            voto = int(input('Qual candidato deseja votar?(0 - branco, 1, 2, 3, 4 ou 5 - nulo): '))
            voto0, voto1, voto2, voto3, voto4, voto5, total_validos = contagem_votos(voto, voto0, voto1, voto2, voto3, voto4, voto5)
            print("Voto registrado com sucesso!\n")        
        elif opcao == 2:
            candidato_vencedor = vencedor(voto1, voto2, voto3, voto4)
            perc1, perc2, perc3, perc4 = percentual_votos(voto1, voto2, voto3, voto4, total_validos)
            ver_resultado(voto0, voto5, total_validos, candidato_vencedor, perc1, perc2, perc3, perc4)
        


def vencedor(voto1, voto2, voto3, voto4):
    mais_votos = max(voto1, voto2, voto3, voto4)
    if mais_votos == 0:
        return 'Nenhum voto registrado'
    
    empates = 0
    
    if voto1 == mais_votos:
        empates += 1
    if voto2 == mais_votos:
        empates += 1
    if voto3 == mais_votos:
        empates += 1
    if voto4 == mais_votos:
        empates += 1

    if empates > 1:
        return 'Empate'
    
    if mais_votos == voto1:
        return 'Candidato 1'
    elif mais_votos == voto2:
        return 'Candidato 2'
    elif mais_votos == voto3:
        return 'Candidato 3'
    elif mais_votos == voto4:
        return 'Candidato 4'
    

def contagem_votos(voto, voto0, voto1, voto2, voto3, voto4, voto5):
    if voto == 0:
        voto0 += 1
    elif voto == 1:
        voto1 += 1
    elif voto == 2:
        voto2 += 1
    elif voto == 3:
        voto3 += 1
    elif voto == 4:
        voto4 += 1
    elif voto == 5:
        voto5 += 1 
    total = voto1 + voto2 + voto3 + voto4
    return voto0, voto1, voto2, voto3, voto4, voto5, total

def percentual_votos(voto1, voto2, voto3, voto4, total):
    if total == 0:
        return 0, 0, 0, 0
    
    p1 = (voto1 / total) * 100
    p2 = (voto2 / total) * 100
    p3 = (voto3 / total) * 100
    p4 = (voto4 / total) * 100
    return p1, p2, p3, p4
   
def menu():
    texto_menu = '''
    --- ELEIÇÕES ---
    1 - Votar
    2 - Ver Resultado
    3 - Encerrar
    ----------------
'''
    print(texto_menu)

def ver_resultado(voto0, voto5, total_validos, candidato_vencedor, perc1, perc2, perc3, perc4):
    tela = f'''
    --- RESULTADOS ---
    Total de votos válidos: {total_validos}
    Total de votos brancos: {voto0}
    Total de votos nulos: {voto5}
    Percentual Candidato 1: {perc1}%
    Percentual Candidato 2: {perc2}%
    Percentual Candidato 3: {perc3}%
    Percentual Candidato 4: {perc4}%
    Vencedor(es): {candidato_vencedor}
'''
    print(tela)

main()