class Matrix:
    def __init__(self, data):
        self.validar(data)
        self.data = data
        self.rows = len(data)
        self.cols = len(data[0])

    def validar(self, data):
        if not data:
            raise ValueError("Matriz vazia")

        tamanho = len(data[0])

        for linha in data:
            if len(linha) != tamanho:
                raise ValueError("Linhas com tamanhos diferentes")

    def determinante(self):

        if self.rows != self.cols:
            raise ValueError("Matriz não é quadrada")

        A = [row[:] for row in self.data]
        n = self.rows

        det = 1
        sinal = 1

        for k in range(n):

            pivo = A[k][k]

            # pivotamento
            if pivo == 0:
                t = k + 1
                while t < n and A[t][k] == 0:
                    t += 1

                if t == n:
                    return 0

                # troca de linhas
                for j in range(n):
                    A[k][j], A[t][j] = A[t][j], A[k][j]

                sinal *= -1
                pivo = A[k][k]

            # eliminação
            for i in range(k+1, n):
                fator = A[i][k] / pivo
                for j in range(k, n):
                    A[i][j] -= fator * A[k][j]

        # produto da diagonal
        for i in range(n):
            det *= A[i][i]

        return det * sinal