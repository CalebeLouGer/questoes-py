codigo = int(input("Digite o código: "))
salario = float(input("Digite o salário: "))
nome = input("Digite o nome: ")
ativo = True

print(f"Código: {codigo}\nNome: {nome}\nSalário: R$ {salario:.2f}\nAtivo: {ativo}")


idade = int(input("Digite a idade: "))
if idade > 18:
    print("Maior de idade")
else:
    print("Menor de idade")