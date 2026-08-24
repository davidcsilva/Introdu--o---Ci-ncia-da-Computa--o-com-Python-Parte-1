numero = int(input("Digite um número inteiro: "))

# Trata números negativos, caso o usuário digite um
numero = abs(numero)

soma = 0

while numero > 0:
    soma += numero % 10  # Pega o último dígito
    numero //= 10        # Remove o último dígito

print(soma)
