valores = list(int(input(f"Digite o {i+1}º número: ")) for i in range(5))       # Aqui a lista "valores" recebe 5 valores do usuário
print(f'\nSua lista é a {valores}')

print(f'\nO MAIOR valor digitado foi o {max(valores)} na posição {valores.index(max(valores))+1}')      # Aqui "max", "min" vão verificar quais são os maiores e menores
print(f'O MENOR valor digitado foi o {min(valores)} na posição {valores.index(min(valores))+1}')        # números da lista, e "index" verifica em que posição eles estão
