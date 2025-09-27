temperatura = float(input('Digite a temperatura do servidor: '))
if temperatura > 30:
    print('Alerta: Temperatura alta')
elif temperatura < 30:
    print('A temperatura está baixa')
else:
    print('A temperatura está normal')
