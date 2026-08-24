def ePrimo(k):
    if k < 2:
        return False
    i = 2
    while i * i <= k:
        if k % i == 0:
            return False
        i += 1
    return True


def n_primos(n):
    qtd = 0
    i = 2
    while i <= n:
        if ePrimo(i):
            qtd += 1
        i += 1
    return qtd