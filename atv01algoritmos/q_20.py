#20. Leia uma temperatura em °C, 
# calcule e escreva a equivalente em °F. (t°F = (9 * t°C + 160) / 5)

temperatura = float(input('Temperatura(°C): '))

fahrenheit = (9 * temperatura + 160) / 5

print(f'{temperatura}°C é equivalnte a {fahrenheit}°F.')