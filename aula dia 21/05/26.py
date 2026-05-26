def verificar_maioridade(ano_nascimento, ano_atual):
    idade = ano_atual - ano_nascimento
    
    if idade >= 18:
        status = "Maior de idade"
    else:
        status = "Menor de idade"
        
    return idade, status
ano_nasc = int(input("Digite o ano de nascimento: "))
ano_at = int(input("Digite o ano atual: "))
idade_final, resultado = verificar_maioridade(ano_nasc, ano_at)
print(f"Idade: {idade_final} anos")
print(f"Status: {resultado}")
