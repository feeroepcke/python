# # nome = 'jonas'
# #
# # print(len(nome))
# #
# # # len é uma abreviação para length
# crie um algoritmo que recebe um nome
# e define se é um nome grande ou não
# acima de 8 caracteres é grande

nome = input('Nome:')

if len(nome) >8:
    print('Nome grande')
elif len(nome) <=8:
    print('Nome pequeno')
