semana = ["Domingo", "Segunda-Feira", "Terça-Feira", "Quarta-Feira", "Quinta-Feira", "Sexta-Feira", "Sábado"]
tem = [8]

for x in semana:
    tem.append(float(input("Digite a temperatura de " + x + ": ")))

med = sum(tem)/7

minimo = min(tem)
maximo = max(tem)

print(f"Esse foi o valor mínimo: {minimo}")
print(f"Esse foi o valor máximo: {maximo}")
print(f"Esse foi o valor médio: {med}")
    



