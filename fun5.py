def alfabeto(texto):
    vogais = "aeiouAEIOU"
    contar = 0

    for x in texto:
        if x in vogais:
            contar +=1
    return contar

frase = input("Digite uma frase: ")
resultado = alfabeto(frase)
print("Quantidade de vogais: ", resultado)