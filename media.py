primeira_nota = float(input('Digite a primeira nota: '))
segunda_nota = float(input('Digite a segunda nota: '))
terceira_nota = float(input('Digite a terceira nota: '))
media = (primeira_nota + segunda_nota + terceira_nota) / 3
print('A média do aluno é: ', round(media,2))

if media >=7:
    print('Aluno Aprovado')
elif 5 <= media < 7:
    print('Aluno em Recuperação')
else:
    print('Aluno Reprovado')