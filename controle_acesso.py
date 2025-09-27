hora_atual = int(input('Digite a hora atual: '))
if hora_atual < 8:
    print('Bom dia')
elif hora_atual < 18:
    print('Boa tarde')
else:
    print('Acesso negado')