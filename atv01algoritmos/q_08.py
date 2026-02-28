#8. Leia 2 números, calcule e escreva 
# a divisão da soma pela subtração dos números lidos.

num1 = int(input('Digite o número: '))
num2 = int(input('Digite o número: '))

soma = num1 + num1
subtracao = num1 - num2
divisao = soma / subtracao

print(f'Divisão de {soma} por {subtracao} = {divisao:.2f}')
