numero = int(input("Digite um número inteiro: "))

# Trata números negativos, caso o usuário digite um
numero = abs(numero)

possui_adjacentes_iguais = False

while numero >= 10:
    ultimo_digito = numero % 10
    penultimo_digito = (numero // 10) % 10

    if ultimo_digito == penultimo_digito:
        possui_adjacentes_iguais = True
        break

    numero //= 10  # Remove o último dígito para testar o próximo par

if possui_adjacentes_iguais:
    print("sim")
else:
    print("não")
