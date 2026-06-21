#Dada uma matriz de inteiros, me faça uma lista com apenas os numeros pares da matriz

def paresMatriz(matriz):
    return [numero for linha in matriz for numero in linha if numero % 2 == 0]

matriz1 = [
    [1, 2, 3],
    [4, 5, 6]
]
matriz2 = [
    [7, 8],
    [9, 10],
    [11, 12]
]
matriz3 = [
    [2, 4, 6],
    [1, 3, 5],
    [7, 8, 9]
]

print(paresMatriz(matriz1))
print(paresMatriz(matriz2))
print(paresMatriz(matriz3))
