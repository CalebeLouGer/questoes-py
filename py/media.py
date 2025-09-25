notaA = float(input("Digite a primeira nota: "))
notaB = float(input("Digite a segunda nota: "))

media = (notaA + notaB) / 2

if media >= 7:
    print(f"Aprovado com média {media:.2f}")
else:
    print(f"Recuperação com média {media:.2f}")