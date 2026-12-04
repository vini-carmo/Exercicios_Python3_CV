numero = tuple(int(input(f"Digite o {i+1}º número: ")) for i in range(4))     # Essa estrutura faz "numero" virar uma tupla e receber 4 valores do usuário

print(f'\nVocê digitou os valores {numero}')
print(f'O número 9 apareceu {numero.count(9)} vezes')       # Aqui o programa mostra quantas vezes o número 9 foi digitado na tupla
if 3 in numero:                                         # Se o número 3 for digitado na tupla, o programa mostra em qual posição ele foi digitado
    print(f'O número 3 apareceu na {numero.index(3) + 1}° posição')
else:
    print('O valor 3 não foi digitado')
print(f'Os valores pares digitados foram ', end='')    # Essa estrutura toda abaixo verifica se existem números pares digitados na tupla e mostra quais são eles
for n in numero:
    if n % 2 == 0:
        print(f'{n} ', end='')
