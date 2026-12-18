lista = []                                            # Variável "lista" será a lista principal com os dados do usuário
dados = []                # "dados" será a lista que receberá os valores do usuário e depois irá passá-los para "lista"
maior = menor = 0                                     # Variáveis para saber o maior e menor peso digitado pelo usuário

while True:                                                          # Looping infinito para rodar e só parar com break
    dados.append(str(input('Nome: ')))                                   # Aqui #dados" recebe o nome e peso do usuário
    dados.append(float(input('Peso(KG): ')))

    if len(lista) == 0:                       # Se não for digitado nada em "lista", "maior" e "menor" é igual a posição 1 de "dados" (peso)
        maior = menor = dados[1]
    else:                               # Se não, essa estrutura denomina o maior e menor número de peso (posição 1) nas variáveis "maior" e "menor"
        if dados[1] > maior:
            maior = dados[1]
        if dados[1] < menor:
            menor = dados[1]

    lista.append(dados[:])                                        # Aqui passa todos os valores de "dados" para "lista"
    dados.clear()                                                           # Aqui clear() exclui os valores de "dados"

    decisao = str(input('Quer continuar? [S/N] ')).upper().strip()      # Aqui serve para o usuário escolher se quer ou não encerrar o programa
    if 'N' in decisao:
        break

print(f'\nForam cadastradas {len(lista)} pessoas')                            # Aqui "len" conta quantas pessoas foram cadastradas em "lista"
print(f'O maior peso foi de {maior} KG. Peso de ', end='')
for p in lista:
    if p[1] == maior:                    # Se a posição "p[1]" for igual ao maior número, ele identifica "p[0]" como a pessoa desse número
        print(f'{p[0]} ', end='')
print(f'\nO menor peso foi de {menor} KG. Peso de ', end='')
for p in lista:
    if p[1] == menor:                    # Se a posição "p[1]" for igual ao menor número, ele identifica "p[0]" como a pessoa desse número
        print(f'{p[0]} ', end='')
