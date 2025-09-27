macas = int(input('Digite a quantidade de maçãs vendidas: '))
bananas = int(input('Digite a quantidade de bananas vendidas: '))

if macas > bananas:
    print('O vendedor vendeu mais maçãs do que bananas')
elif macas < bananas:
    print('O vendedor vendeu mais bananas do que maçãs')
else:
    print('O vendedor vendeu a mesma quantidade de maçãs e bananas')

