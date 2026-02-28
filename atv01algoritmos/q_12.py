# 12. Leia o salário de um trabalhador
#  e escreva seu novo salário com um aumento de 25%.

salario = float(input('Valor do Salário: '))

com_aumento = (salario * (25/100)) + salario

print(f'Novo valor do salário: R${com_aumento:.2f}')