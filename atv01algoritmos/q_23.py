# 23. Leia um valor em kg (quilograma), 
# calcule e escreva o equivalente em g (grama).

valor_kg = float(input('Valor em kg: '))

valor_g = valor_kg * 1000

print(f'{valor_kg}kg é equivalente a {valor_g:.2f} gramas.')