# nome = 'fernanda'
# nome2 = 'pedro'
#
#
#
# # operadores de comparação
# # == igual
# # > maior
# # >= maior ou igual
# # < menor
# # <= menor ou igual
# # != diferente
#
# # como verificar se os 2 nomes são iguais?
#
# if nome == nome2:
#     print('Iguais')
# else:
#     print('Diferentes')
#
# base = 10
# altura = 10
#
# if base == altura:
#     print('Quadrado')
# else:
#     print('Retângulo')
#
# crie um programa que recebe
# 2 valores, e informe qual foi o maior lançado
#
# numero1 = int(input('Digite um número'))
# numero2 = int(input('Digite outro número'))
#
# if numero1 > numero2:
#     print('Número 1 é maior')
# else:
#     print('Número 2 é maior')
#
# numero1 = int(input('Digite um número'))
# numero2 = int(input('Digite outro número'))
#
# if numero1 == numero2:
#     print('Iguais')
# elif (numero1 > numero2):
#     print('Numero 1 é maior')
# else:
#     print('Número 2 é maior')
# Crie um programa que recebe 4 notas, calcule a média, e ao final
# informa se o aluno está aprovado ou reprovado.
# a média mínima pra aprovação é 7

nota1 = float(input('Digite sua nota 1: '))
nota2 = float(input('Digite sua nota 2: '))
nota3 = float(input('Digite sua nota 3: '))
nota4 = float(input('Digite sua nota 4: '))
media = (nota1 + nota2 + nota3 + nota4) / 4

if media >= 7:
    print('Aprovado')
elif media <7:
    print('Reprovado')

print('Média:',media)