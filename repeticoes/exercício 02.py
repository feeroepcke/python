# Criar um algoritmo que soma todos os números de 1 a 10:
#
# soma = 0
# for i in range(1,11):
#     # soma = soma + i
#     soma += i
# print(soma)
#
# Crie um algoritmo que exiba todos os números pares
# de 2 a 100
#
# for i in range(2,101,2):
#     print(i)
#
#
# Crie um algoritmo que exibe os números de 100 até 50;
#
# for i in range(100,49,-1):
#      print(i)

# Criar um algoritmo que solicita um número inicial e número final,
# e exibese na tela os números entre os informados

numero1 = int(input('Número inicial'))
numero2 = int(input('Número final'))

for i in range(numero1,numero2+1):
    print(i)
    