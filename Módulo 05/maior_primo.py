def ePrimo(k):
    if k < 2:
        return False
    i = 2
    while i * i <= k:
        if k % i == 0:
            return False
        i += 1
    return True

def maior_primo(n):
    maior = 2
    i = 2
    while i <= n:
        if ePrimo(i):
            maior = i
        i += 1
    return maior