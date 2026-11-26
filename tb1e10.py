i = 1
v = int(input("Digite um valor de 1 a 10: "))
while ( v < 1 or v > 10 ):
    v = int(input("VALOR INVÁLIDO! DIGITE OUTRO VALOR ENTRE 1 E 10: "))
while( i <= 10):
    print(f"{v} x {i} = {v * i} \n")
    i += 1