menu = '''
[1] Real
[2] Dolar
[3] Euro
[4] Libra'''
real_dolar = 5.02
real_euro = 5.85
real_libra = 6.79

print(menu)
entrada = int(input('Qual moeda voce tem'))
saida = int(input('Qual moeda voce deseja'))
valor = float(input('Quanto voce deseja da moeda de saída'))

valor_em_reais = 0
if entrada == 1 and saida == 1:
    valor_em_reais = valor
elif entrada == 2:
    valor_em_reais = valor * real_dolar
elif entrada == 3:
    valor_em_reais = valor * real_euro
elif entrada == 4:
    valor_em_reais = valor * real_libra



if saida == 1: #quer dolar
    print ('Valor em reais', valor_em_reais)
elif saida == 2: #quer dolar
    print('Valor em dólares', valor_em_reais/real_dolar)
elif saida == 3: #quer euro
    print('Valor em euros', valor_em_reais/real_euro)
elif saida == 4: #quer libra
    print('Valor em libras', valor_em_reais/real_libra)