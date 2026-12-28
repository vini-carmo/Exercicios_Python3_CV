from random import randint
from time import sleep

lista = []
jogos = []

quant = int(input('\nQuantos jogos deseja gerar? '))
tot = 1

while tot <= quant:
    cont = 0
    while True:
        numero = randint(1, 60)

        if numero not in lista:
            lista.append(numero)
            cont = cont + 1

        if cont >= 6:
            break

    lista.sort()
    jogos.append(lista[:])
    lista.clear()
    tot = tot + 1

for i, l in enumerate(jogos):
    print(f'Jogo {i+1}: {l}')
    sleep(1)
