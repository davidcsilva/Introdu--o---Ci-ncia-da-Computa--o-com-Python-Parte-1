# Recebe o número inteiro do usuário
numero = int(input("Digite um número inteiro: "))

# Verifica se o número é divisível por 3 E por 5 simultaneamente
if numero % 3 == 0 and numero % 5 == 0:
    print("FizzBuzz")
else:
    print(numero)
