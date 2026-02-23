cliente = {}

cliente["nome"] = input("Digite o nome: ")
cliente["idade"] = input("Digite a idade: ")
cliente["cidade"] = input("Digite a cidade: ")
cliente["telefone"] = input("Digite o telefone: ")

print("\n=== Informações do Cliente ===")
for chave, valor in cliente.items():
    print(f"{chave.capitalize()}: {valor}")