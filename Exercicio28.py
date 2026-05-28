num = int(input('Digite um número para contar de 1 á 100: '))
x = str(input('Digite "C" para crescente e "D" para decrescente: ')).upper()

for c in range(num, 101):
    if x == 'C':
        print(c)

for d in range(100, num -1, -1):
    if x == 'D':
        print(d)