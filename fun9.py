def exibir_perfil(nome, **dados):
    print("\n******* Perfil *******")
    print(f"Nome: {nome}")
    for chave, valor in dados.items():
        print(f"{chave.capitalize()}: {valor}")
nome_usuario = input("Digite o nome: ")
extras = {}

while True:
    continuar = input("Deseja adicionar mais alguma informação? (s/n): ").strip().lower()
    if continuar != 's':
        break
    
    chave = input("Qual informação? (ex: idade, cidade, raça): ").strip()
    valor = input(f"Digite o valor para '{chave}': ").strip()
    extras[chave] = valor

exibir_perfil(nome_usuario, **extras)
