# 33. Leia um número inteiro (3 dígitos), 
# calcule e escreva a soma do número com seu inverso.
# (Ex.: número = 532 ; inverso = 235 ; soma = 532 + 235 = 767).

num = int(input('Número inteiro de 3 dígitos: '))

c = num // 100
d = (num % 100) // 10
u = (num % 10) 
inverso = (u * 100) + (d * 10) + c

soma = num + inverso

print(f'{num} + {inverso} = {soma}')