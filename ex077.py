palavras = ("aprender", "programar", "linguagem", "python", "curso")        # Aqui a tupla "palavras" recebe algumas palavras como valores strings

for palavra in palavras:                                               # Esse laço "for" percorre e mostra as palavras da tupla "palavras", colocando-as em maiúsculo
    print(f"\nNa palavra {palavra.upper()} temos as vogais: ", end="")
    for letra in palavra:     # Esse laço "for" percorre as letras de cada palavra, e o "if" verifica se existe vogal com a função "in", e mostra essas vogais em minúsculo
        if letra in "aeiou":
            print(letra.lower(), end=" ")
