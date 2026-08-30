class Servidor:
    """Representa um servidor em um ambiente de infraestrutura simulado."""

    def __init__(self, nome, sistema, ip):
        self.nome = nome
        self.sistema = sistema
        self.ip = ip
        self.status = "Offline"

    def iniciar(self):
        """Coloca o servidor em estado Online."""
        self.status = "Online"
        print(f"Servidor {self.nome} iniciado.")

    def desligar(self):
        """Coloca o servidor em estado Offline."""
        self.status = "Offline"
        print(f"Servidor {self.nome} desligado.")

    def apresentar(self):
        """Exibe as informações atuais do servidor."""
        print("\n===== SERVIDOR =====")
        print(f"Nome: {self.nome}")
        print(f"Sistema operacional: {self.sistema}")
        print(f"Endereço IP: {self.ip}")
        print(f"Status: {self.status}")


def executar():
    servidores = [
        Servidor("Servidor-01", "Linux", "192.168.1.10"),
        Servidor("Servidor-02", "Linux", "192.168.1.11"),
    ]

    print("\n========== CLOUDLAB ==========")

    for servidor in servidores:
        servidor.apresentar()
        servidor.iniciar()

    print("\n========== STATUS ATUALIZADO ==========")

    for servidor in servidores:
        servidor.apresentar()

    print("\n========== DESLIGANDO SERVIDORES ==========")

    for servidor in servidores:
        servidor.desligar()


if __name__ == "__main__":
    executar()
