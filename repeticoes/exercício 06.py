# Fatorial
#crie um programa que recebe um número, e retorna o seu fatorial

# 5
# 5x4x3x2
# 6
# 6x5x4x3x2

numero = int(input('Número:'))
fatorial = 1

for i in range(1, numero, +1):
    fatorial *= i
print('fatoral', fatorial)