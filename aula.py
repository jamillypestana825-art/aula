valor_original = float(input("Digite o valor original do produto: R$ "))
desconto = valor_original * 0.15
preco_final = valor_original - desconto
print(f"Valor do desconto: R$ {desconto:.2f}")
print(f"Preço final a pagar: R$ {preco_final:.2f}")
