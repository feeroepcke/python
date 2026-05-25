# Crie um algoritmo que recebe o nome de uma pessoa e classifique:
# Começa com vogal
# Começa com consoante

# ínicio e fim iguais
# # ínicio e fim diferentes
#
# nome= 'Fernanda'
# print(len(nome))
#
# print(nome[0])

nome = input('Nome:').upper()

if nome[0] == 'A' or nome[0] == 'E' or nome[0] == 'I' or nome[0] == 'O' or nome[0] == 'U':
    print('Começa com vogal')
else:
    print('Começa com consoante')
if nome[0] == nome[-1]:
    print('Ínicio e fim iguais')
else:
    print('Ínicio e fim diferentes')