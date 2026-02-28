# 29. Leia um número inteiro de meses, 
# calcule e escreva quantos anos e quantos meses ele corresponde.

meses = int(input('Valor meses: '))

anos = meses // 12
resto_meses = meses % 12

print(f'{meses} meses são {anos} ano(s) e {resto_meses} meses.')