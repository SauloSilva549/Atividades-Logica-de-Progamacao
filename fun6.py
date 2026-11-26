def filtrapares(listanumeros):
    return [num 
            for num in listanumeros 
            if num % 2 == 0]

entrada = input("Digite os números inteiros separados pelo espaço: ")
numeros = [int(x) for x in entrada.split()]

resultado = filtrapares(numeros)
print("Números pares:", resultado)

