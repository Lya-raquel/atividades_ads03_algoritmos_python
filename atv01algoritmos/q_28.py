# 28. Leia um número inteiro de horas, 
# calcule e escreva quantas semanas, quantos dias e quantas horas ele corresponde.

horas = int(input('Valor horas: '))

semanas = horas // 168
dias = (horas % 168) // 24
resto_horas = (horas % 168) % 24

print(f'{horas} horas são {semanas} semana(s), {dias} dia(s) e {resto_horas} hora(s).')