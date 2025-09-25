qtd = 0
soma = 0
media = 0
valor = float(input("Digite um valor: "))

while (valor > 0.0):
    soma += valor
    qtd += 1
    valor = float(input("Digite um valor: "))

media = soma / qtd
print(f"Total da soma: {soma:.2f}\nQuantidade da valores: {qtd}\nMédia: {media:.2f}")