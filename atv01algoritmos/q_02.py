# 2. Leia um valor em horas e um valor em minutos, 
# calcule e escreva o equivalente em minutos.

horas = int(input('Horas: '))
minutos = int(input('Minutos: '))

horas_minutos = horas * 60
total_minutos = horas_minutos + minutos

print(f'Total de minutos: {total_minutos}')
