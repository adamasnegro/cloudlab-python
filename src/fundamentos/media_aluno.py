def calcular_media(notas):
    """Calcula a média aritmética de uma lista de notas."""
    if not notas:
        raise ValueError("A lista de notas não pode estar vazia.")
    return sum(notas) / len(notas)


def verificar_situacao(media, media_aprovacao=6.0):
    """Retorna a situação do aluno de acordo com a média mínima."""
    return "Aprovado" if media >= media_aprovacao else "Reprovado"


def executar():
    print("\n===== MÉDIA DO ALUNO =====")

    nome = input("Digite o nome do aluno: ").strip()

    notas = []
    for i in range(4):
        while True:
            try:
                nota = float(input(f"Digite a {i + 1}ª nota: "))
                if nota < 0 or nota > 10:
                    print("A nota deve estar entre 0 e 10.")
                    continue
                notas.append(nota)
                break
            except ValueError:
                print("Digite um valor numérico válido.")

    media = calcular_media(notas)
    situacao = verificar_situacao(media)

    print("\n===== RESULTADO =====")
    print(f"Aluno: {nome}")
    print(f"Média final: {media:.2f}")
    print(f"Situação: {situacao}")


if __name__ == "__main__":
    executar()
