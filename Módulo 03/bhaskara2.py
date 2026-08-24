import math

# Recebe os parâmetros a, b e c da equação ax² + bx + c
a = float(input("Digite o coeficiente a: "))
b = float(input("Digite o coeficiente b: "))
c = float(input("Digite o coeficiente c: "))

# Calcula o delta (b² - 4ac)
delta = b**2 - 4 * a * c

# Verifica as condições com base no valor de delta
if delta < 0:
    print("esta equação não possui raízes reais")
elif delta == 0:
    raiz = -b / (2 * a)
    print(f"a raiz desta equação é {raiz}")
else:
    raiz_delta = math.sqrt(delta)
    r1 = (-b + raiz_delta) / (2 * a)
    r2 = (-b - raiz_delta) / (2 * a)
    
    # Ordena as duas raízes em ordem crescente
    menor = min(r1, r2)
    maior = max(r1, r2)
    
    print(f"as raízes da equação são {menor} e {maior}")
        
