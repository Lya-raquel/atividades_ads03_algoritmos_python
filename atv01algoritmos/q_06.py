# 6. Leia uma velocidade em km/h, 
# calcule e escreva esta velocidade em m/s. (Vm/s = Vkm/h / 3.6)

velocidade_kmh = float(input('Velocidade: '))

velocidade_ms = velocidade_kmh / 3.6

print(f'Velocidade em m/s: {velocidade_ms:.2f}')