lista = []                                                  # Variáveis declaradas como listas por conta do []
par = []
impar = []

while True:            # Looping infinito para rodar e só pausar com o break, adicionando números do usuário em "lista"
    lista.append(int(input('Digite um número: ')))             # Aqui .append() adiciona os números na variável "lista"

    decisao = str(input('Quer continuar? [S/N] ')).strip().upper()
    if decisao in 'N':                              # Aqui serve para o usuário decidir se quer ou não parar o programa
        break

for p, i in enumerate(lista):   # Aqui o "i" é o número dentro da lista, pois "enumerate" conta a posição e depois o valor
    if i % 2 == 0:              # Então se o número de "i" for par, ele é adicionado na lista "par"
        par.append(i)
    else:                       # Se o número de "i" for ímpar, ele é adicionado na lista "impar"
        impar.append(i)

print(f'\nA lista completa é {lista}')
print(f'A lista de pares é {par}')
print(f'A lista de ímpares é {impar}')
