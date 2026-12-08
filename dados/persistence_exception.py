class PersistenceException(Exception):
    def __init__(self, operacao: str, problema: str, valor=None):
        self.operacao = operacao
        self.problema = problema
        self.valor = valor

        valor_texto = repr(valor) if valor is not None else "nenhum"
        mensagem = (f"[{operacao}] {problema} | Valor: {valor_texto}")
        super().__init__(mensagem)