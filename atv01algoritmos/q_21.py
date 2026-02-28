#21. Leia uma temperatura em °F, 
# calcule e escreva a equivalente em °C. (t°C = (5 * t°F - 160) / 9).

temperatura = float(input('Temperatura(°F): '))

celsius = (5 * temperatura - 160) / 5

print(f'{temperatura}°F é equivalnte a {celsius}°C.')