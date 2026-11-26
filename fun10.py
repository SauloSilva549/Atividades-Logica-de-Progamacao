# ESCOPO GLOBAL: definida fora de qualquer função.
mglobal = " eu sou global!"
# Pode ser lida dentro e fora das função em todo programa
def escopos():
    # ESCOPO LOCAL: criada dentro da função.
    mlocal = "eu sou local!"
    # Só existe aqui dentro e só pode usar aqui dentro
    print("Fora da função ->", mglobal)  # Funciona
    print("Dentro da função ->", mlocal)   # Funciona
escopos()
print("Fora da função ->", mglobal)  # Funciona

# Tentar acessar mlocal que tá fora da função gera erro , pois ela deixa de existir quando a função termina, usamos o: 
# print("Fora da função ->", mensagem_local)
