numero_conta = input("Digite o número da conta: ")
nome_cliente = input("Digite o nome do cliente: ")
saldo = float(input("Digite o saldo: "))

conta = (numero_conta, nome_cliente, saldo)

print("\nTupla completa:", conta)
print("Nome do cliente:", conta[1])
print("Saldo: R$", conta[2])