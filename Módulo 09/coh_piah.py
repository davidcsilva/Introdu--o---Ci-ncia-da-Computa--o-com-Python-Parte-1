import re


def le_assinatura():
    """Lê os valores dos traços linguísticos do modelo e devolve a assinatura."""
    print("Bem-vindo ao detector automático de COH-PIAH.")
    print("Informe a assinatura típica de um aluno infectado:")

    wal = float(input("Entre o tamanho médio de palavra: "))
    ttr = float(input("Entre a relação Type-Token: "))
    hlr = float(input("Entre a Razão Hapax Legomana: "))
    sal = float(input("Entre o tamanho médio de sentença: "))
    sac = float(input("Entre a complexidade média da sentença: "))
    pal = float(input("Entre o tamanho médio de frase: "))

    return [wal, ttr, hlr, sal, sac, pal]


def le_textos():
    """Lê os textos de entrada até que seja digitado um texto vazio."""
    i = 1
    textos = []
    texto = input(f"\nDigite o texto {i} (aperte enter para sair): ")
    while texto:
        textos.append(texto)
        i += 1
        texto = input(f"\nDigite o texto {i} (aperte enter para sair): ")

    return textos


def separa_sentencas(texto):
    """A função recebe um texto e devolve uma lista das sentenças."""
    sentencas = re.split(r'[.!?]+', texto)
    if sentencas[-1] == '':
        sentencas.pop()
    return sentencas


def separa_frases(sentenca):
    """A função recebe uma sentença e devolve uma lista das frases."""
    return re.split(r'[,:;]+', sentenca)


def separa_palavras(frase):
    """A função recebe uma frase e devolve uma lista das palavras."""
    return frase.split()


def n_palavras_unicas(lista_palavras):
    """Devolve o número de palavras que aparecem uma única vez."""
    freq = {}
    unicas = 0
    for palavra in lista_palavras:
        p = palavra.lower()
        if p in freq:
            if freq[p] == 1:
                unicas -= 1
            freq[p] += 1
        else:
            freq[p] = 1
            unicas += 1
    return unicas


def n_palavras_diferentes(lista_palavras):
    """Devolve o número de palavras diferentes utilizadas."""
    freq = {}
    for palavra in lista_palavras:
        p = palavra.lower()
        freq[p] = True
    return len(freq)


def calcula_assinatura(texto):
    """Calcula a assinatura linguística de um dado texto."""
    sentencas = separa_sentencas(texto)
    frases = []
    for s in sentencas:
        frases.extend(separa_frases(s))

    palavras = []
    for f in frases:
        palavras.extend(separa_palavras(f))

    n_palavras = len(palavras)
    n_sentencas = len(sentencas)
    n_frases = len(frases)

    tamanho_palavras = sum(len(p) for p in palavras)
    tamanho_sentencas = sum(len(s) for s in sentencas)
    tamanho_frases = sum(len(f) for f in frases)

    wal = tamanho_palavras / n_palavras if n_palavras > 0 else 0
    ttr = n_palavras_diferentes(palavras) / n_palavras if n_palavras > 0 else 0
    hlr = n_palavras_unicas(palavras) / n_palavras if n_palavras > 0 else 0
    sal = tamanho_sentencas / n_sentencas if n_sentencas > 0 else 0
    sac = n_frases / n_sentencas if n_sentencas > 0 else 0
    pal = tamanho_frases / n_frases if n_frases > 0 else 0

    return [wal, ttr, hlr, sal, sac, pal]


def compara_assinaturas(as_a, as_b):
    """Devolve o grau de similaridade entre duas assinaturas."""
    soma = sum(abs(as_a[i] - as_b[i]) for i in range(6))
    return soma / 6.0


def avalia_textos(textos, ass_cp):
    """Devolve o número (1-indexed) do texto mais provável de COH-PIAH."""
    menor_similaridade = float('inf')
    texto_infectado = 1

    for idx, texto in enumerate(textos, start=1):
        ass_texto = calcula_assinatura(texto)
        similaridade = compara_assinaturas(ass_texto, ass_cp)

        if similaridade < menor_similaridade:
            menor_similaridade = similaridade
            texto_infectado = idx

    return texto_infectado


def main():
    ass_cp = le_assinatura()
    textos = le_textos()
    infectado = avalia_textos(textos, ass_cp)
    print(f"\nO autor do texto {infectado} está infectado com COH-PIAH")


if __name__ == "__main__":
    main()