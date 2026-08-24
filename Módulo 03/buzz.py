# Recebe o número inteiro do usuário
numero = int(input("Digite um número inteiro: "))

# Verifica se o número é divisível por 5 (resto da divisão por 5 é igual a 0)
if numero % 5 == 0:
    print("Buzz")
else:
    print(numero)
