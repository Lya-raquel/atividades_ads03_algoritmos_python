# 30. Leia um número inteiro de minutos, 
# calcule e escreva quantos dias, quantas horas e quantos minutos ele corresponde.

minutos = int(input('Valor minutos: '))

dias = minutos // 1440
horas = (minutos % 1440) // 60
resto_minutos = (minutos % 1440) % 60

print(f'{minutos} minutos são {dias} dia(s), {horas}hora(s) e {resto_minutos}minuto(s).')