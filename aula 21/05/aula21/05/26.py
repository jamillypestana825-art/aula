valor_hora = float(input("Quanto você ganha por hora? "))
horas_trabalhadas = float(input("Quantas horas você trabalhou no mês? "))
salario_bruto = valor_hora * horas_trabalhadas
desconto_inss = salario_bruto * 0.08
salario_liquido = salario_bruto - desconto_inss
print("\n--- Folha de Pagamento ---")
print(f"Salário Bruto   : R$ {salario_bruto:.2f}")
print(f"Desconto INSS   : R$ {desconto_inss:.2f}")
print(f"Salário Líquido : R$ {salario_liquido:.2f}")