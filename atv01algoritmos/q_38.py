# 38. Leia 2 (duas) frações (numerador e denominador), 
# calcule e escreva a soma destas frações, escrevendo o
# resultado em forma de fração.

num1, den1 = map(int, input('Numerador e denominador da primeira fração: ').split())
num2, den2 = map(int, input('Numerador e denominador da segunda fração: ').split())

soma_num = (num1 * den2) + (num2 * den1)
denominador = den1 * den2

print(f'A soma das frações: {num1}/{den1} + {num2}/{den2} = {soma_num}/{denominador}')