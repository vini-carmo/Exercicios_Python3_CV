ficha = []                                                          # Variável declarada como lista para guardar os dados dos alunos

while True:                                                         # Loop infinito para receber os dados dos alunos e só parar no break
    nome = str(input('Nome: '))
    nota1 = float(input('Nota 1: '))
    nota2 = float(input('Nota 2: '))
    media = (nota1 + nota2) / 2

    ficha.append([nome, [nota1, nota2], media])             # Aqui guarda os dados digitados pelo usuário em "ficha", criando 2 listas dentro de uma

    decisao = str(input('Quer continuar? [S/N] ')).upper().strip()          # Aqui verifica se o usuário quer ou não continuar digitando notas de alunos
    if decisao == 'N':
        break

print('-=' * 30)

print(f'{"No.":<4}{"NOME":<10}{"MÉDIA":>8}')                        # Essa estrutura toda abaixo serve para mostrar o boletim do aluno com as notas
print('-' * 26)

for i, a in enumerate(ficha):
    print(f'{i:<4}{a[0]:<10}{a[2]:>8.1f}')

while True:                                                        # Aqui serve para se o usuário desejar saber as notas de algum aluno
    print('-' * 30)
    opc = int(input('Mostrar notas de qual aluno? (999 interrompe) '))

    if opc == 999:
        print('\nPrograma finalizado!')
        break

    if opc <= len(ficha) - 1:
        print(f'\nNotas de {ficha[opc][0]} são {ficha[opc][1]}')
