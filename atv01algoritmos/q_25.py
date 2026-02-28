# 25. Leia um número inteiro de metros, 
# calcule e escreva quantos Km e quantos metros ele corresponde.

metros = int(input('Valor em metros: '))

valor_km = metros // 1000
valor_m = metros % 1000

print(f'{metros}m é equivalente a {valor_km}km e {valor_m} metros.')