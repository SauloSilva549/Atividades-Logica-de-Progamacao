def saudar (nome , horario = 1):
    if horario == 1:
        return (f"Bom dia , {nome}")
    elif horario == 2:
        return (f"Boa tarde , {nome}")
    elif horario == 3:
        return(f"Boa noite , {nome}")
    else:
        return(f" dia , {nome}")
nome = str(input("Digite your name: "))
horario = int(input("Digite o horário (1 , 2 , 3): "))
print(saudar(nome , horario))