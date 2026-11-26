def amedia(n1, n2, n3):
    media = (n1 + n2 + n3) / 3
    
    if media >= 7.0:
        situacao = "Aprovado"
    elif media >= 5.0:
        situacao = "Recuperação"
    else:
        situacao = "Reprovado"
        
    return f"Média: {media:.1f} , logo sua situação é: {situacao}"

print(amedia(8.0, 7.5, 9.0)) 
print(amedia(5.0, 6.0, 6.5)) 
print(amedia(3.0, 4.5, 4.0))  
