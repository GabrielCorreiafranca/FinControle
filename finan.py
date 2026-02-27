import os
import matplotlib.pyplot as plt

arquivo = "financeiro.txt"
saldo = 0

if os.path.exists(arquivo):
    with open(arquivo, "r", encoding="utf-8") as f:
        for linha in f:
            partes = linha.strip().split(";")

            if len(partes) != 3:
                continue 

            tipo, valor, categoria = partes
            valor = float(valor)

            if tipo == "entrada":
                saldo += valor
            elif tipo == "gasto":
                saldo -= valor

while True:
    print("\n=== FINCONTROL ===")
    print("Saldo atual: R$", round(saldo, 2))
    print("1 - Registrar entrada")
    print("2 - Registrar gasto")
    print("3 - Ver histórico")
    print("4 - Ver gráfico de gastos")
    print("5 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        valor = float(input("Valor da entrada: "))
        categoria = input("Categoria: ")

        with open(arquivo, "a", encoding="utf-8") as f:
            f.write(f"entrada;{valor};{categoria}\n")

        saldo += valor
        print("✔ Entrada registrada.")

    elif opcao == "2":
        valor = float(input("Valor do gasto: "))
        categoria = input("Categoria: ")

        with open(arquivo, "a", encoding="utf-8") as f:
            f.write(f"gasto;{valor};{categoria}\n")

        saldo -= valor
        print("✔ Gasto registrado.")

    elif opcao == "3":
        print("\n--- HISTÓRICO ---")

        if os.path.exists(arquivo):
            with open(arquivo, "r", encoding="utf-8") as f:
                for linha in f:
                    partes = linha.strip().split(";")

                    if len(partes) != 3:
                        continue

                    tipo, valor, categoria = partes
                    print(f"{tipo.upper()} - R$ {valor} ({categoria})")
        else:
            print("Nenhum registro encontrado.")

    elif opcao == "4":
        gastos = {}

        if os.path.exists(arquivo):
            with open(arquivo, "r", encoding="utf-8") as f:
                for linha in f:
                    partes = linha.strip().split(";")

                    if len(partes) != 3:
                        continue

                    tipo, valor, categoria = partes
                    valor = float(valor)

                    if tipo == "gasto":
                        if categoria in gastos:
                            gastos[categoria] += valor
                        else:
                            gastos[categoria] = valor

            if gastos:
                categorias = list(gastos.keys())
                valores = list(gastos.values())

                plt.bar(categorias, valores)
                plt.title("Gastos por Categoria")
                plt.xlabel("Categoria")
                plt.ylabel("Valor (R$)")
                plt.show()
            else:
                print("Nenhum gasto registrado.")
        else:
            print("Arquivo não encontrado.")

    elif opcao == "5":
        print("Encerrando sistema...")
        break

    else:
        print("Opção inválida.")