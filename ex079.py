valores = []    # Variável "valores" declarada como lista por conta do []
while True:     # Loop infinito para o programa rodar, parando apenas no "break"
    n = int(input(f'Digite os números da sua lista: '))                           # Aqui "n" recebe os números do usuário

    if n not in valores:        # Aqui se em "n" não for digitado um número repetido pelo usuário, o programa adiciona esse número em "valores"
        valores.append(n)
    else:                       # Se esse número digitado pelo usuário já estiver em "valores", ele não adiciona
        print('Esse valor já foi adicionado na lista!')

    decisao = str(input('Deseja continuar? [S/N] ')).strip().upper()    # Se o usuário digitar "N", o programa se encerra
    if decisao == 'N':
        break

valores.sort()      # Aqui a função "sort()" serve para ordenar em ordem CRESCENTE os números que estão em "valores"
print(f'\nSua lista é a {valores}')
