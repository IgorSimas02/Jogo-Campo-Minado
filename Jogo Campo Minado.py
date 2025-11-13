import random

tamanho = 5
minas = 5

tabuleiro = [[' ' for _ in range(tamanho)] for _ in range(tamanho)]

for _ in range(minas):
    x = random.randint(0, tamanho - 1)
    y = random.randint(0, tamanho - 1)
    tabuleiro[x][y] = '*'

reveladas = set()

while True:
    print(" " + " ".join(str(i) for i in range(tamanho)))
    for i in range(tamanho):
        print(i, end=" ")
        for j in range(tamanho):
            if (i, j) in reveladas:
                print(tabuleiro[i][j], end=" ")
            else:
                print("■", end=" ")
        print()

    try:
        x = int(input("Linha: "))
        y = int(input("Coluna: "))
    except ValueError:
        print("Digite números válidos!")
        continue

    if not (0 <= x < tamanho and 0 <= y < tamanho):
        print("Coordenada inválida!")
        continue

    if tabuleiro[x][y] == '*':
        print("BOOM! Você perdeu!")
        break

    vizinhas = 0
    for i in range(x - 1, x + 2):
        for j in range(y - 1, y + 2):
            if 0 <= i < tamanho and 0 <= j < tamanho:
                if tabuleiro[i][j] == '*':
                    vizinhas += 1

    tabuleiro[x][y] = str(vizinhas)
    reveladas.add((x, y))
    if len(reveladas) == tamanho * tamanho - minas:
        print("Você venceu!")
        break