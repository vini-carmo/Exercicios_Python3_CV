from random import randint      # Importo a função "randint" da biblioteca "random" para escolher números aleatórios entre 0 e 10

sorteio = tuple(randint(0, 10) for c in range(5))      # Aqui "tuple" transforma a variável "sorteio" em uma tupla e, com o laço "for", adiciona na variável 5 números aleatórios que o "randint" sorteou
print(f'\nA lista de números sorteada foi: {sorteio}')      # Aqui mostra a lista com os 5 números sorteados

print(f'\nO maior número digitado foi: {max(sorteio)}')     # Aqui mostra qual foi o maior número sorteado
print(f'\nO menor número digitado foi: {min(sorteio)}')     # Aqui mostra qual foi o menor número sorteado
