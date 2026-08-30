import numpy as np


def analisar_acessos(acessos):
    """Retorna métricas básicas de uma série de acessos."""
    dados = np.array(acessos)

    return {
        "total": np.sum(dados),
        "media": np.mean(dados),
        "maior": np.max(dados),
        "menor": np.min(dados),
        "dobro": dados * 2,
    }


def executar():
    acessos = np.array([120, 250, 180, 430, 390])
    metricas = analisar_acessos(acessos)

    print("\n========== MONITORAMENTO DE ACESSOS ==========")
    print(f"Acessos registrados: {acessos}")
    print(f"Acessos multiplicados por 2: {metricas['dobro']}")
    print(f"Total de acessos: {metricas['total']}")
    print(f"Média de acessos: {metricas['media']:.2f}")
    print(f"Maior quantidade: {metricas['maior']}")
    print(f"Menor quantidade: {metricas['menor']}")


if __name__ == "__main__":
    executar()
