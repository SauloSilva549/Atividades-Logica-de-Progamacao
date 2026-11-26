def somatd(*numeros):
    return sum(numeros)
entrada = input("Digite os números separados por espaço: ")
lista_numeros = [float(x) for x in entrada.split()]
resultado = somatd(*lista_numeros)
print(f"Soma total: {resultado}")

