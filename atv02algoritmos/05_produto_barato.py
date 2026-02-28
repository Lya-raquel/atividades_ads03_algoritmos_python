produto1, produto2, produto3 = map(float, input('Digite o valor dos três produtos: ').split())

mais_barato = min(produto1, produto2, produto3)

print(f'{mais_barato} é o mais barato')