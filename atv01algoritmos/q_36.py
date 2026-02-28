# 36. Leia a idade de uma pessoa expressa em anos,
#  meses e dias e escreva-a expressa apenas em dias.

ano, meses, dias = map(int, input('Digite sua idade(Expressa em anos, meses e dias): ').split())

dias_anos = ano * 365
dias_meses = meses * 30
soma_dias = dias_anos + dias_meses + dias

print(f'Total  em dias: {soma_dias}')

