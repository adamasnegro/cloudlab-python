def executar():
    # Lista: servidores gerenciados
    servidores = [
        "Servidor-01",
        "Servidor-02",
        "Servidor-03",
    ]
    servidores.append("Servidor-04")

    # Tupla: endereço IP e máscara
    endereco_ip = ("192.168.1.10", "255.255.255.0")

    # Set: portas únicas
    portas = {22, 80, 443, 80, 22, 8080}

    # Dicionário: configuração do servidor
    servidor = {
        "nome": "Servidor-01",
        "sistema": "Linux",
        "ip": "192.168.1.10",
        "status": "Online",
    }

    print("\n========== LISTA ==========")
    print(f"Servidores: {servidores}")
    print(f"Quantidade de servidores: {len(servidores)}")

    print("\n========== TUPLA ==========")
    print(f"Endereço IP: {endereco_ip[0]}")
    print(f"Máscara: {endereco_ip[1]}")

    print("\n========== SET ==========")
    print(f"Portas disponíveis: {sorted(portas)}")
    print(f"Quantidade de portas únicas: {len(portas)}")

    print("\n========== DICIONÁRIO ==========")
    for chave, valor in servidor.items():
        print(f"{chave.capitalize()}: {valor}")


if __name__ == "__main__":
    executar()
