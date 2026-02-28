# 31. Leia um número inteiro (4 dígitos binários), 
# calcule e escreva o equivalente na base decimal.

num = input('Número inteiro de 4 dígitos binários: ')

num_decimal = int(num, 2)

print(f'{num} na base decimal: {num_decimal}')