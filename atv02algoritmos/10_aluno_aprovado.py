def main():
    nota1 = float(input('Nota 1: '))
    nota2 = float(input('Nota 2: '))

    media = (nota1 + nota2) / 2
    conceito = verificar_conceito(media)
    mensagem = mostrar_mensagem(conceito)

    mostrar_tela(nota1, nota2, media, conceito, mensagem)


def verificar_conceito(media):
    if media <= 4:
        return 'E'
    elif media <= 6:
        return 'D'
    elif media <= 7.5:
        return 'C'
    elif media <= 9:
        return 'B'
    elif media <= 10:
        return 'A'


def mostrar_mensagem(conceito):
    if conceito == 'A' or conceito == 'B' or conceito == 'C':
        return 'APROVADO'
    elif conceito == 'D' or conceito == 'E':
        return 'REPROVADO'

def mostrar_tela(nota1, nota2, media, conceito, mensagem):
    exibir = f'''
    Primeira nota: {nota1}
    Segunda nota: {nota2}
    Conceito correspondente: {conceito}
    Você foi {mensagem}!
    '''
    print(exibir)


main()