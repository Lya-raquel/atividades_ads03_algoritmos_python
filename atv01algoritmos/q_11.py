#11. Leia um número inteiro (3 dígitos) 
# e escreva o inverso do número. (Ex.: número = 532 ; inverso = 235)

num = int(input('Número: '))

c = num // 100
d = (num % 100) // 10
u = (num % 10) 

print(f'{u}{d}{c}')