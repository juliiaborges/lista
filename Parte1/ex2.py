estoque = []

for i in range(1, 5):
    quantidade = int(input(f"Digite a quantidade em estoque do produto {i}: "))
    estoque.append(quantidade)

print("\nLista completa do estoque:", estoque)
print("Estoque do primeiro produto:", estoque[0])
print("Estoque do último produto:", estoque[-1])
print("Quantidade total de produtos no estoque:", sum(estoque))