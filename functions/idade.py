def idade(ano_nascimento, ano_atual):
    return ano_atual - ano_nascimento
ano_atual = int(input('Digite o ano atual: '))
ano_nascimento = int(input('Digite o ano de nascimento: '))
print(idade(ano_nascimento, ano_atual))