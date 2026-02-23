# Cadastro
produtos = []
precos = []

print("=== CADASTRO DE PRODUTOS ===")
for i in range(4):
    nome = input(f"Digite o nome do produto {i + 1}: ")
    produtos.append(nome)

for i in range(4):
    preco = float(input(f"Digite o preço do produto '{produtos[i]}': R$ "))
    precos.append(preco)

# Exibição
print("\n=== LISTA DE PRODUTOS ===")
print("Produtos:", produtos)
print("Preços:", precos)

print("\n=== PRIMEIRO PRODUTO ===")
print(f"Produto: {produtos[0]} | Preço: R$ {precos[0]:.2f}")

print("\n=== ÚLTIMO PRODUTO ===")
print(f"Produto: {produtos[-1]} | Preço: R$ {precos[-1]:.2f}")

total = sum(precos)
print(f"\n=== VALOR TOTAL DA COMPRA ===")
print(f"Total: R$ {total:.2f}")

# Alteração
print("\n=== ALTERAÇÃO DE PRODUTO ===")
novo_produto = input("Digite o nome do novo produto para substituir a posição 1: ")
produtos[1] = novo_produto

print("\n=== LISTA ATUALIZADA ===")
print("Produtos:", produtos)