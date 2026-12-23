matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]          # Lista "matriz" iniciada com três matrizes dentro dela, cada uma com 3 posições de valor 0
somapar = maior = somacoluna = 0                # Variáveis contadoras iniciadas em 0

for linha in range(0, 3):    # Esse "for linha" repete 3x o "for coluna", recebendo os valores do usuário e colocando eles na linha e nas colunas da matriz
    for coluna in range(0, 3):
        matriz[linha][coluna] = int(input(f'Digite um valor para {linha}, {coluna}: '))

print(f'\nSua matriz é:')
for linha in range(0, 3):       # Essa estrutura repete esses laços e mostra os valores digitados na ordem linha e depois coluna
    for coluna in range(0, 3):
        print(f'[{matriz[linha] [coluna]:^5}]', end='')

        if matriz[linha][coluna] % 2 == 0:      # Aqui serve para calcular a soma dos números pares digitados
            somapar = somapar + matriz[linha][coluna]


    print()             # Esse print serve para quebrar a linha

print(f'\nA soma dos valores pares é {somapar}')

for linha in range(0, 3):                              # Aqui serve para calcular a soma dos números da terceira coluna
    somacoluna = somacoluna + matriz[linha][2]
print(f'A soma dos valores da terceira coluna é {somacoluna}')

for c in range(0, 3):                                                     # Aqui calcula o maior valor da segunda linha
    if c == 0:
        maior = matriz[1][c]
    elif matriz[1][c] > maior:
        maior = matriz[1][c]
print(f'O maior valor da segunda linha é {maior}')
