#10. Leia 2 números inteiros, 
# calcule e escreva o quociente e o resto da divisão do 1o pelo 2o.

num1 = int(input('Digite o número: '))
num2 = int(input('Digite o número: '))

quociente = num1 // num2
resto = num1 % num2

print(f'Quociente: {quociente}')
print(f'Resto: {resto}')