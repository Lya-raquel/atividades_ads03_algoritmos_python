nota1 = float(input('Digite a nota 1: '))
nota2 = float(input('Digite a nota 2: '))

media = (nota1 + nota2) / 2

if media >= 7:
    print(f'Aprovado, média: {media}')
elif media < 7:
    print(f'Reprovado, {media}')
elif media == 10:
    print(f"Aprovado com Distinção, {media}")