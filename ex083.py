expr = str(input('Digite sua expressão: '))     # Aqui o usuário vai digitar sua expressão com ou sem parênteses
pilha = []     # Variável declarada como lista. Como toda string é uma lista de caracteres, iremos usar um "for" para pegar cada parênteses dessa lista

for simb in expr:       # Aqui para cada abertura de parênteses digitado em "expr", ele será adicionado em "pilha"
    if simb == '(':
        pilha.append('(')
    elif simb == ')':       # Aqui para cada fechamento de parênteses, ele verifica com "len" se o tamanho da "pilha" está vazia ou não
        if len(pilha) > 0:   # Ou seja, se a pilha estiver com pelo menos um parênteses, ele remove o último com "pop"
            pilha.pop()
        else:       # Se em "pilha" não tiver nenhum parêntese fechando, ele adiciona um ")" em "pilha", ou seja teve mais parêntese fechando do que abrindo
            pilha.append(')')
            break

if len(pilha) == 0:     # Se não tiver nenhum parêntese pendente em "pilha", a expressão está correta
    print('\nSua expressão está CORRETA!')
else:                                       # Se tiver, ela está errada
    print('\nSua expressão está ERRADA!')
