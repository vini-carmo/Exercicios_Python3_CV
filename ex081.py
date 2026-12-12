lista = []                                                  # Variável "lista" declarada como uma lista por conta do []

while True:            # Looping infinito para rodar e só pausar com o break, adicionando números do usuário em "lista"
    lista.append(int(input('Digite um número: ')))  # Aqui .append() adiciona os números na variável "lista"

    decisao = str(input('Quer continuar? [S/N] ')).strip().upper()
    if decisao in 'N':                              # Aqui serve para o usuário decidir se quer ou não parar o programa
        break

print(f'\nVocê digitou {len(lista)} números na lista')      # Aqui "len" conta e mostra quantos valores tem em "lista"

lista.sort(reverse=True)       # Aqui essa função faz com que a ordem de "lista" seja revertida para ordem descrescente
print(f'Os valores da lista em ordem decrescente são {lista}')

if 5 in lista:                      # Se na variável "lista" for digitado 5, então o programa mostra na tela a mensagem
    print('O valor 5 FAZ parte da lista!')
else:
    print('O valor 5 NÃO faz parte da lista!')
