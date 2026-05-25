# Crie um algoritmo que recebe 10 números, e retorna:
# - A soma entre eles
# - A média aritmética simples
# - Quantos eram pares
# - Quantos eram ímpares
# - Quantos positivos
# - Quantos negativos
# - Quantos zeros
# - Maior valor
# - Menor valor

soma = 0
pares = 0
impares = 0
positivo = 0
negativo = 0
zero = 0


for i in range(10):
    numero = int(input('Digite um número:'))

    soma += numero

    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

    if numero > 0:
        positivo += 1
    elif numero == 0:
        zero += 13
    else:
        negativo += 1

    if i == 0:
        minimo, maximo = numero, numero
    if numero > maximo:
        maximo = numero
        if numero < minimo:
            minimo = numero

media = soma / 10

print('Soma:', soma)
print('Media:', media)
print('Pares:', pares)
print('Ímpares:', impares)
print('Positivos:', positivo)
print('Negativo', negativo)
print('Zeros:', zero)
print('Máximo:', maximo)
print('Mínimo:', minimo)





