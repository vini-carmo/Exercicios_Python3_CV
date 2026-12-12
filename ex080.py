lista = []                                                      # Variável "lista" declarada como lista por conta do []
for c in range (0, 5):                                       # Laço "for" para ler 5 valores do usuário na vairável "n"
    n = int(input('Digite um valor: '))
    if c == 0 or n > lista[-1]:     # Se for o primeiro número inserido ou se ele for maior que o último da lista "lista[-1]", o .append() o adiciona na última posição de "lista"
        lista.append(n)
        print('Adicionado ao final da lista...')
    else:
        pos = 0                     # Aqui ele percorre da posição 0 até a última posição, no caso a 5
        while pos < len(lista):     # ou seja, enquanto a posição for menor que 5...
            if n <= lista[pos]:     # Se o número em "n" for menor ou igual a posição da "lista", o "insert" insere esse número na posição determinada
                lista.insert(pos, n)
                print(f'Adicionado na posição {pos} da lista...')
                break
            pos += 1
print(f'\nOs valores adicionados em ordem foram {lista}')
