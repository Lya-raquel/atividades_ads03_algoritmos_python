def main():
    letra = (input('Digite uma letra: ').strip()).upper()

    if eh_vogal(letra):
        print('É vogal.')
    elif eh_consoante(letra):
        print('É consoante.')
    else:
        print('Letra inválida.')


def eh_vogal(entrada:str):
    vogais = 'AEIOU'

    return len(entrada) == 1 and entrada.isalpha() and entrada in vogais


def eh_consoante(entrada:str):
    return len(entrada) == 1 and entrada.isalpha() and not eh_vogal(entrada)


main()