# 18. Leia o valor do raio de uma circunferência, 
# calcule e escreva seu comprimento.(c = 2 * p * r)

import math

raio = float(input('Raio: '))

comprimento = 2 * math.pi * raio

print(f'Comprimento: {comprimento:.2f}')