# random = aleatório
# randint = aleatório inteiro
#
from random import randint

cabecalho = '''
  #                                                
  #   ▀          █                                 
  # ▄▄▄    ▄▄▄   █   ▄   ▄▄▄   ▄ ▄▄   ▄▄▄▄    ▄▄▄  
  #   █   █▀ ▀█  █ ▄▀   █▀  █  █▀  █  █▀ ▀█  █▀ ▀█ 
  #   █   █   █  █▀█    █▀▀▀▀  █   █  █   █  █   █ 
  #   █   ▀█▄█▀  █  ▀▄  ▀█▄▄▀  █   █  ██▄█▀  ▀█▄█▀ 
  #   █                               █            
  # ▀▀                                ▀            '''
menu= '''
Escolha sua opção
[1] Pedra
[2] Papel
[3] Tesoura
Escolha'''


print(cabecalho)
opcao = int(input(menu))
valor = randint(1,3)

#verificar se a opcao escolhida é válida
if 1 <= opcao <= 3:
    print('Jogada Válida')
    if opcao == valor:
        print('Empate')
    elif opcao == 1 and valor == 3 or opcao == 2 and valor == 1 or opcao == 3 and valor == 2:
        print('Voce ganhou')
    else:
        print('Voce perdeu')

    if opcao == 1:
        print('Voce jogou pedra')
    elif opcao == 2:
        print('Voce jogou papel')
    else:
        print('Voce jogou tesoura')

    if valor == 1:
        print('PC jogou pedra')
    elif valor == 2:
        print('PC jogou papel')
    else:
        print('PC jogou tesoura')
else:
    print('Jogada Inválida')



