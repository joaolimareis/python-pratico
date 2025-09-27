while True:
    login = input('Digite seu login: ')
    senha = input('Digite sua senha: ')
    if len(login) < 5:
        print("O nome de usuário deve ter pelo menos 5 caracteres.")
        continue
    if len(senha) < 8:
        print("A senha deve ter pelo menos 5 caracteres.")
        continue
    print('Login realizado com sucesso')
    break
