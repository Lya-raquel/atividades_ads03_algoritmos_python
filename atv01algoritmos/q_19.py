# 19. Leia o valor do raio de uma esfera, 
# calcule e escreva seu volume. (v = (4 * p * r3) / 3) (p = 3,14)

import math

raio = float(input('Raio: '))

volume = (4 * math.pi * (raio ** 3)) / 3

print(f'Volume: {volume:.2f}')