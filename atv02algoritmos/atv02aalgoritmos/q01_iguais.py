num1 = int(input('Digite um número: '))
num2 = int(input('Digite um número: '))
num3 = int(input('Digite um número: '))

números = {num1, num2, num3} 

if num1 != num2 != num3 and num1 != num3: 
    print('Não existem números iguais.') 
else: print(len(números))