numeros = []

num = int(input("Digite um número: "))
while num != 0:
    numeros.append(num)
    num = int(input("Digite um número: "))

for n in numeros[::-1]:
    print(n)