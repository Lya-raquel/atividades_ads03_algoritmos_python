# 13. Leia um valor em real (R$), calcule e escreva 70% deste valor.

valor = float(input('Valor (R$): '))

parte_valor = valor * (70/100)

print(f'70% de {valor}: R${parte_valor:.2f}')