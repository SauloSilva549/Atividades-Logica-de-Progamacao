lst = []

for x in range(5):
    item = input(f"Digite um item {x + 1}° item: ")
    lst.append(item)
print("O primeiro item é ",lst[0])
print("O último item é ",lst[-1])