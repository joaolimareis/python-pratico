def numeros_pares(lista):
    return [num for num in lista if num % 2 == 0]

numeros = (input("Digite os números: ")).split()
pares = filter(lambda x: x % 2 == 0, map(int, numeros))
print(list(pares))
