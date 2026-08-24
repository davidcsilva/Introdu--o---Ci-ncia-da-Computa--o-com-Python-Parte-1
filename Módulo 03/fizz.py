# Recebe o número inteiro do usuário
numero = int(input("Digite um número inteiro: "))

# Verifica se o número é divisível por 3 (resto da divisão por 3 é igual a 0)
if numero % 3 == 0:
    print("Fizz")
else:
    print(numero)
