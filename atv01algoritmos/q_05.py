#5. Leia um número inteiro (3 dígitos),
#  calcule e escreva a soma de seus elementos (C + D + U).

num = int(input('Digite um numero inteiro de 3 digitos: '))

centena = num // 100
dezena = (num % 100) // 10
unidade = (num % 10) 

print(f'{centena} + {dezena} + {unidade} = {num}')
