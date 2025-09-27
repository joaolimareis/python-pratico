def saudacao_dia():
    print('Bom dia')
def saudacao_tarde():
    print('Boa tarde')
def saudacao_noite():
    print('Boa noite')
def saudacao():
    hora_atual = int(input('Digite a hora atual: '))
    if hora_atual <= 8:
        saudacao_dia()
    elif hora_atual < 18:
        saudacao_tarde()
    else:
        saudacao_noite()
saudacao()
