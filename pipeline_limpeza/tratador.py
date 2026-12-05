class TratadorDados:
    """Responsável pelo tratamento de valores ausentes."""

    def __init__(self):
        self.valores_preenchimento = {}
        self.ajustado = False

    def ajustar(self, df):
        for coluna in ["BMI", "MentHlth", "PhysHlth"]:
            self.valores_preenchimento[coluna] = (
                df[coluna].median()
            )

        for coluna in ["HighBP", "Age"]:
            self.valores_preenchimento[coluna] = (
                df[coluna].mode().iloc[0]
            )

        self.ajustado = True
        return self

    def transformar(self, df):
        if not self.ajustado:
            raise ValueError("Execute ajustar() primeiro.")

        df = df.copy()
        relatorio = {}

        for coluna, valor in self.valores_preenchimento.items():
            relatorio[coluna] = int(df[coluna].isna().sum())
            df[coluna] = df[coluna].fillna(valor)

        return df, relatorio

    def ajustar_transformar(self, df):
        self.ajustar(df)
        return self.transformar(df)
