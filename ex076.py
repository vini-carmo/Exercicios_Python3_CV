listagem = ('Lápis', 1.75,              # Aqui a tupla "listagem" recebe os nomes e preços dos produtos
            'Borracha', 2.00,           # Dessa forma como está escrito, os nomes sempre ficam em posições pares e os preços em posições ímpares
            'Caderno', 15.90,           # Influenciando diretamente na variável "pos" do laço for
            'Estojo', 25.00,
            'Transferidor', 4.20,
            'Compasso', 9.99,
            'Mochila', 120.00,
            'Caneta', 15.00,
            'Livro', 34.90,)

print(f'\n{"LISTAGEM DE PREÇOS":^45}')      # Aqui mostra "LISTAGEM DE PREÇOS" centralizado dentro de 45 caracteres

for pos in range(0, len(listagem)):         # Aqui o laço "for" mostra todos os nomes dos produtos e os preços, iniciando em 0 e a função "len" indicando a última posição da variável
    if pos % 2 == 0:
        print(f'{listagem[pos]:.<40}', end='')      # Aqui mostra os nomes primeiro na esquerda pois estão em posições pares
    else:
        print(f' R${listagem[pos]:>7.2f}')          # Aqui mostra os preços na direita pois estão em posições ímpares
