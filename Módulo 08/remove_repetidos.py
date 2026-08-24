def remove_repetidos(lista):
    sem_repetidos = []
    for item in lista:
        if item not in sem_repetidos:
            sem_repetidos.append(item)
    sem_repetidos.sort()
    return sem_repetidos