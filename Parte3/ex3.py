produtos = []

continuar = 's'
while continuar.lower() == 's':
    nome = input("Nome do produto: ")
    preco = float(input("Preço do produto: "))
    quantidade = int(input("Quantidade do produto: "))

    tupla_produto = (nome, preco)
    dict_quantidade = {"quantidade": quantidade}

    produtos.append({"produto": tupla_produto, "estoque": dict_quantidade})

    continuar = input("Deseja adicionar outro produto? (s/n): ")

print("\n===== LISTA DE PRODUTOS =====")
for i, item in enumerate(produtos, 1):
    nome, preco = item["produto"]
    quantidade = item["estoque"]["quantidade"]
    print(f"\nProduto {i}:")
    print(f"  Nome: {nome}")
    print(f"  Preço: R$ {preco:.2f}")
    print(f"  Quantidade: {quantidade}")