lista = [[], []]                                                   # Lista "lista" iniciada com duas listas dentro dela

for c in range(1, 8):                                 # Laço "for" que se repete 7 vezes, colocando valores do usuário dentro de "numeros"
    numeros = int(input(f'Digite o {c}º número: '))
    if numeros % 2 == 0:                              # Se os números forem pares, eles entram na primeira lista dentro de "lista" (posição [0])
        lista[0].append(numeros)
    else:                                             # Se os números forem ímpares, eles entram na segunda lista dentro de "lista" (posição [1])
        lista[1].append(numeros)

lista[0].sort()                                         # Aqui o sort() coloca os valores das listas em ordem crescente
lista[1].sort()
print(f'\nOs números pares digitados foram: {lista[0]}')
print(f'Os números ímpares digitados foram: {lista[1]}')
