numero = ('zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove','dez',    # Tupla "numero" inicializada com valores de "zero" a "vinte"
'onze', 'doze', 'treze','quatorze','quinze','dezesseis','dezessete','dezoito','dezenove','vinte')

while True:     # Loop infinito para rodar independente de condição
    n = int(input('Digite um número entre 0 e 20: '))                   # "n" recebe um valor inteiro do usuário
    if n > 20:                                          # Se "n" for maior que 20, o programa pede novamente um valor inteiro para o usuário
        print('\nNúmero invalido!', end=' ')
    if 0 <= n <= 20:                            # Com a estrutura abaixo, se "n" for entre 0 e 20, o programa mostra esse número por extenso
        print(f'\nVocê digitou o número {numero[n]}.')
        decisao = str(input('Você quer continuar? [S/N] ')).strip().upper()[0]      # Aqui o programa pergunta se o usuário quer continuar ou não
        if decisao == 'N':
            break
