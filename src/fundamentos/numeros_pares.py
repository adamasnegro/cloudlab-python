def obter_numeros_pares(inicio, fim):
    """Retorna os números pares dentro do intervalo informado."""
    return [numero for numero in range(inicio, fim + 1) if numero % 2 == 0]


def executar():
    print("\n===== NÚMEROS PARES DE 1 A 20 =====")

    for numero in obter_numeros_pares(1, 20):
        print(numero)


if __name__ == "__main__":
    executar()
