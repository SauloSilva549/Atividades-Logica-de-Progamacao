def somar(a, b):
    return a + b
def subtrair(a, b):
    return a - b
def multiplicar(a, b):
    return a * b
def dividir(a, b):
    if b == 0:
        return "Erro: Divisão por zero não é permitida."
    return a / b
def executa(a, b, operacao):
    return operacao(a, b)
op = {"+": somar,"-": subtrair,"*": multiplicar,"/": dividir}
try:
    num1 = float(input("Digite o primeiro número: "))
    sim = input("Digite a operação (+, -, *, /): ").strip()
    num2 = float(input("Digite o segundo número: "))

    if sim in op:
        funcao = op[sim]
        resultado = executa(num1, num2, funcao)
        print(f"Resultado: {resultado}")
    else:
        print("Operação inválida! Use apenas +, -, * ou /.")
except ValueError:
    print("Erro: Por favor, digite apenas números válidos.")