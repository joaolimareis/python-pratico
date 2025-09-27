distancia_percorrida = float(input('Digite a distância percorrida em km: '))

if distancia_percorrida <= 100:
    print('Você percorreu 100 km, valor do pedagio: R$ 10,00')
elif 100 < distancia_percorrida <= 200:
    print('Você percorreu entre 100 e 200 km, valor do pedagio: R$ 20,00')
else:
    print('Você percorreu mais de 200 km, valor do pedagio: R$ 30,00')