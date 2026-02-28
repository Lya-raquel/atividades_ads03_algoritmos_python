# 3. Leia um valor em minutos, calcule e escreva o equivalente em horas
#  e minutos.

minutos = int(input('Minutos: '))

horas = minutos // 60
minut = minutos % 60

print(f'{horas}h e {minut}min')