nota1 = float(input('Digite a primeira nota: '))
nota2 = float(input('Digite a segunda nota: '))
nota3 = float(input('Digite a terceira nota: '))
nota4  = float(input('Digite a quarta nota: '))
media = (nota1 + nota2 + nota3 + nota4)/4
print (f'Sua média final foi: {media}')
if media >= 6.0:
    print('Você foi aprovado!')
elif media <= 4.0:
    print('Repetiu seu bosta!')