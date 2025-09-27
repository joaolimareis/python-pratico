renda_mensal =  float(input('Digite sua renda mensal: '))
valor_parcela = float(input('Digite o valor da parcela: '))

if renda_mensal > 2000 and valor_parcela <= renda_mensal * 0.3:
    print('Empréstimo aprovado')
elif renda_mensal <= 2000:
    print('Valor insuficiente ')
else:
    print('Empréstimo negado')