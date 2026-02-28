# 35. Leia um número inteiro (4 dígitos), 
# calcule e escreva a soma dos elementos que o compõem.
#  Ex.: número = 9534 ; soma = 9+5+3+4 = 21.

num = input('Número inteiro de 4 dígitos: ')

soma = 0
for digito in num:
    soma += int(digito)
print(soma)