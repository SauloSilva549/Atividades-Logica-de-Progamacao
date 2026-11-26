def paizin (numero):
    if numero % 2 == 0:
        return "True"
    else:
        return "False"

numero = int(input("Digite one number: "))
print(paizin(numero))