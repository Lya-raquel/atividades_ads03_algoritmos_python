# 26. Leia um número inteiro de dias,
#  calcule e escreva quantas semanas e quantos dias ele corresponde.

dias = int(input('Valor dias: '))

semanas = dias // 7
dias_resto = dias % 7

print(f'{dias} dia(s) equivale(m) a {semanas} semanas e {dias_resto} dias')