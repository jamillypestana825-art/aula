valor = int(input("Digite o valor que deseja sacar: R$ "))
notas50 = valor // 50
resto = valor % 50
notas10 = resto // 10
print(f"Notas de R$ 50: {notas50}")
print(f"Notas de R$ 10: {notas10}")