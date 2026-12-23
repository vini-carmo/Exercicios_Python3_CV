matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]          # Lista "matriz" iniciada com três matrizes dentro dela, cada uma com 3 posições de valor 0

for linha in range(0, 3):       # Esse "for linha" repete 3x o "for coluna", recebendo os valores do usuário e colocando eles na linha e nas colunas da matriz
    for coluna in range(0, 3):
        matriz[linha][coluna] = int(input(f'Digite um valor para {linha}, {coluna}: '))

print(f'\nSua matriz é:')
for linha in range(0, 3):       # Essa estrutura repete esses laços e mostra os valores digitados na ordem linha e depois coluna
    for coluna in range(0, 3):
        print(f'[{matriz[linha] [coluna]:^5}]', end='')
    print()             # Esse print serve para quebrar a linha
