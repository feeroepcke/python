# criar um algoritmo que recebe 3 lados de um triangulo,
# e classifica entre:
# Isosceles -> 2 lados iguais
# Escaleno -> 3 lados diferentes
# Equilátero -> 3 lados iguais
# Não triangulo -> quando um lado é maior que a soma dos outros 2
lado1 = int(input('Lado 1:'))
lado2 = int(input('Lado 2:'))
lado3 = int(input('Lado 3:'))

# primeiro verificar se realmente é um triangulo

if lado1+lado2 < lado3 or lado2+lado3 < lado1 or lado1+lado3 < lado2:
    print('Não é um triangulo')
elif lado1 == lado2 or lado2 == lado3 or lado1 == lado3:
    print('Isósceles')
elif lado1 == lado2 == lado3:
    print('Equilátero')
else:
    print('Escaleno')


