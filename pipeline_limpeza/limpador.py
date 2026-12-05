
import numpy as np


class LimpadorDados:
    """Responsável pela limpeza dos dados cardiovasculares."""

    def __init__(self, df):
        self.df = df.copy()
        self.relatorio = {}

    def remover_duplicatas(self):
        antes = len(self.df)

        self.df = self.df.drop_duplicates().copy()

        self.relatorio["duplicatas_removidas"] = antes - len(self.df)

    def corrigir_categorias(self):
        dominios = {
            "HighBP": [0, 1],
            "Age": range(1, 14)
        }

        for coluna, valores in dominios.items():
            invalidos = (
                self.df[coluna].notna()
                & ~self.df[coluna].isin(valores)
            )

            self.relatorio[f"{coluna}_invalidos"] = int(invalidos.sum())

            self.df.loc[invalidos, coluna] = np.nan

    def corrigir_bmi(self):
        invalidos = self.df["BMI"] <= 0

        self.relatorio["BMI_invalidos"] = int(invalidos.sum())

        self.df.loc[invalidos, "BMI"] = np.nan

        self.relatorio["BMI_acima_100"] = int(
            (self.df["BMI"] > 100).sum()
        )

    def executar(self):
        self.relatorio["registros_iniciais"] = len(self.df)

        self.remover_duplicatas()
        self.corrigir_categorias()
        self.corrigir_bmi()

        self.relatorio["registros_finais"] = len(self.df)

        return self.df, self.relatorio
