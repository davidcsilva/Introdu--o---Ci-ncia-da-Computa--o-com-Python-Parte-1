n = int(input("Digite um número inteiro: "))

if n <= 1:
    print("não primo")
else:
    e_primo = True
    divisor = 2

    # Verifica se há divisores de 2 até a raiz quadrada de n
    while divisor * divisor <= n:
        if n % divisor == 0:
            e_primo = False
            break
        divisor += 1

    if e_primo:
        print("primo")
    else:
        print("não primo")
