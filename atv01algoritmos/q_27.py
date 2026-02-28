# 27. Leia um número inteiro de segundos, 
# calcule e escreva quantas horas, quantos minutos e quantos 
# segundos ele corresponde.

segundos = int(input('Valor segundos: '))

horas = segundos // 3600
minutos = (segundos % 3600) // 60
resto_segundos = (segundos % 3600) % 60

print(f'{segundos}segundos são {horas}h, {minutos}min e {resto_segundos}seg.')