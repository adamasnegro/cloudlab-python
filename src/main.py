def exibir_menu():
    print(
        """
╔══════════════════════════════════════╗
║          ☁️ CLOUDLAB PYTHON          ║
║  Laboratório de Computação em Nuvem ║
╠══════════════════════════════════════╣
║ 1 - Média do aluno                  ║
║ 2 - Números pares                   ║
║ 3 - Classificação de notas          ║
║ 4 - Estruturas de dados             ║
║ 5 - Análise de acessos (NumPy)      ║
║ 6 - Simulação de servidores         ║
║ 0 - Sair                            ║
╚══════════════════════════════════════╝
"""
    )


def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            from src.fundamentos.media_aluno import executar
        elif opcao == "2":
            from src.fundamentos.numeros_pares import executar
        elif opcao == "3":
            from src.fundamentos.classificacao_notas import executar
        elif opcao == "4":
            from src.estruturas.estruturas_dados import executar
        elif opcao == "5":
            from src.analise.analise_acessos import executar
        elif opcao == "6":
            from src.infraestrutura.servidor import executar
        elif opcao == "0":
            print("Encerrando o CloudLab. Até a próxima!")
            break
        else:
            print("Opção inválida.")
            continue

        executar()
        input("\nPressione ENTER para voltar ao menu...")


if __name__ == "__main__":
    main()
