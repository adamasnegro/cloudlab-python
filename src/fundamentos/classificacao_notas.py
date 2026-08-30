def classificar_nota(nota):
    """Classifica uma nota entre 1 e 5."""
    if nota == 5:
        return "Excelente"
    if nota >= 4:
        return "Muito bom"
    if nota >= 3:
        return "Bom"
    if nota >= 2:
        return "Regular"
    return "Ruim"


def executar():
    print("\n===== CLASSIFICAÇÃO DE NOTAS =====")
    print("Digite 0 para encerrar.")

    while True:
        try:
            nota = float(input("\nDigite uma nota de 1 a 5: "))
        except ValueError:
            print("Digite um número válido.")
            continue

        if nota == 0:
            print("Programa encerrado.")
            break

        if nota < 1 or nota > 5:
            print("Nota inválida. Digite um valor entre 1 e 5.")
            continue

        print(f"Classificação: {classificar_nota(nota)}")


if __name__ == "__main__":
    executar()
