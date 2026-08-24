def e_hipotenusa(n):
    i = 1
    while i < n:
        j = 1
        while j < n:
            if i * i + j * j == n * n:
                return True
            j += 1
        i += 1
    return False


def soma_hipotenusas(n):
    soma = 0
    h = 1
    while h <= n:
        if e_hipotenusa(h):
            soma += h
        h += 1
    return soma