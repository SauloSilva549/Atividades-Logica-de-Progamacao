meses = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]
tempmedia = [13]

for x in meses:
    tempmedia.append(float(input("Digite a temperatura de " + x +": ")))

med = sum(tempmedia)/12
print("\nMédia anual:", med)
print("\nTemperaturas acima da média: ")

for i in range(13):
    if tempmedia[i]>med:
        print(meses[i], "-",tempmedia[i], "°C")

