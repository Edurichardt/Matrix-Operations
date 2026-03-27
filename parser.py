import re

def parse_matrix(texto):
    linhas = re.split(r';\s*', texto)

    matriz = []
    for linha in linhas:
        numeros = re.findall(r'-?\d+', linha)
        matriz.append([int(n) for n in numeros])
    return matriz