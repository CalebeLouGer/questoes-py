import csv
import random

def sortear_nome_csv(nome_arquivo_csv, coluna_nomes=0):
    nomes = []
    try:
        with open(nome_arquivo_csv, mode='r', newline='', encoding='utf-8') as arquivo_csv:
            leitor_csv = csv.reader(arquivo_csv)
            for linha in leitor_csv:
                if linha:
                    try:
                        nome = linha[coluna_nomes].strip()
                        if nome: 
                            nomes.append(nome)
                    except IndexError:
                        print(f"Aviso: Linha '{linha}' não tem a coluna {coluna_nomes}. Ignorando.")
                        continue
    except FileNotFoundError:
        print(f"Erro: O arquivo '{nome_arquivo_csv}' não foi encontrado.")
        return None
    except Exception as e:
        print(f"Ocorreu um erro ao ler o arquivo CSV: {e}")
        return None

    if not nomes:
        print("Nenhum nome válido foi encontrado no arquivo CSV.")
        return None
    else:
        nome_sorteado = random.choice(nomes)
        return nome_sorteado


if __name__ == "__main__":
    nome_do_arquivo = 'participantes.csv'
    coluna_dos_nomes = 0  

    print(f"Tentando sortear um nome do arquivo: {nome_do_arquivo}")

    nome_sorteado = sortear_nome_csv(nome_do_arquivo, coluna_dos_nomes)

    if nome_sorteado:
        print(f"\nO nome sorteado é: **{nome_sorteado}**")
    else:
        print("\nNão foi possível sortear um nome.")