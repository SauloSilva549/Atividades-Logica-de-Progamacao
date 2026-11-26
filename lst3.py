list = []
for x in range(3):
    conv = str(input(f" Digite o nome do {x + 1}° convidado : "))
    list.append(conv)
list.pop(0)
print(f"Quem ficou foram: {list}")