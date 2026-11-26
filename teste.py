def soma(dinheiro,custo):
    if (dinheiro >= custo):
        return "compra bem sucedida"
    else:
     return  f"Faltam {custo - dinheiro} reais pra completar a compra , SALDO INSUFICIENTE"
dinheiro = float(input("Quanto de dinheiro: "))
custo = float(input("qual custo: "))
print(soma(dinheiro,custo))