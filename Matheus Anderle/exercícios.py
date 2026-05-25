# crie um algoritmo que recebe uma
# temperatura, e recebe a unidade atual
# ele deve converter para a outra unidade
# Celsius ou Fahrenheit
#
# temperatura: 15
# unidade: F
#
# converter 15F para Celsius
#
# temperatura: 30
# unidade: C
# converter 30 para Fahrenheit

temperatura = float(input('Digite a temperatura: '))
unidade = input('Unidade:').upper()

if unidade == 'C':
    print(temperatura*1.8 + 32)
elif unidade == 'F':
    print((temperatura-32) / 1.8)
