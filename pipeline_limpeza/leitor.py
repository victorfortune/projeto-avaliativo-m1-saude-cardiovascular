import pandas as pd


class LeitorDados:
    """Responsável pela leitura da base de dados."""

    def __init__(self, caminho):
        """Armazena o caminho do arquivo CSV."""
        self.caminho = caminho

    def carregar(self):
        """Carrega o CSV e retorna um DataFrame."""
        dados = pd.read_csv(self.caminho)
        return dados
