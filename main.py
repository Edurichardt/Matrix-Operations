from matrix import Matrix
from parser import parse_matrix

texto = input("Digite a matriz (ex: 1 2; 3 4): ")

data = parse_matrix(texto)
A = Matrix(data)

det = A.determinante()

print("Determinante: ", det)
