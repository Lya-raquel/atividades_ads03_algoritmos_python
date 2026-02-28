# 32. Leia um número inteiro (3 dígitos), 
# calcule e escreva a diferença entre o número e seu inverso.

num = int(input('Número inteiro de 3 dígitos: '))

c = num // 100
d = (num % 100) // 10
u = (num % 10) 
inverso = (u * 100) + (d * 10) + c

diferenca = num - inverso

print(f'{num} - {inverso} = {diferenca}')