class Conta:
    def __init__(self, Nome, Telefone, cpf):
        self.nome_cliente = Nome
        self.telefone_cliente = Telefone
        self.cpf_cliente = cpf
        self.saldo = 0.0
    def saca(self, valor):
        self.saldo -= valor
        return valor

    def deposita(self, valor):
        self.saldo += valor
        return valor

    def calcula_rendimento(self):
        return self.saldo * 0.1

