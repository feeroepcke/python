# Criar um algoritmo que recebe
# o numero total de aulas e o numero de presenças;
# o programa deve calcular a média e a frequencia,
# e após isso informar se foi aprovado ou reprovado.

nota1 = float(input('Nota 1'))
nota2 = float(input('Nota 2'))
nota3 = float(input('Nota 3'))
nota4 = float(input('Nota 4'))

numeroaulas = int(input('Aulas total'))
aulasfeitas = int(input('Aulas frequentadas'))

media = (nota1+nota2+nota3+nota4) / 4
frequencia = aulasfeitas / numeroaulas

if media >= 7 and frequencia >= 0.7:
    print('Aprovado')
else:
    print('Reprovado')