import pandas as pd


class ValidadorDados:
    """Responsável pela inspeção e validação dos dados."""

    def inspecionar(self, dados):
        """Apresenta as características gerais da base."""
        print("\n=== INSPEÇÃO DOS DADOS ===")

        print("\nDimensões:", dados.shape)

        print("\nColunas:")
        print(dados.columns.tolist())

        print("\nTipos de dados:")
        print(dados.dtypes)

        print("\nPrimeiros registros:")
        print(dados.head())

        print("\nEstatísticas descritivas:")
        print(dados.describe())

    def verificar_ausentes(self, dados):
        """Retorna a quantidade de valores ausentes por coluna."""
        ausentes = dados.isna().sum()
        return ausentes[ausentes > 0]

    def verificar_duplicatas(self, dados):
        """Investiga cópias completas e identificadores repetidos."""
        identificador = "id_registro_didatico"

        return {
            "copias_completas": int(dados.duplicated().sum()),
            "ids_repetidos": int(
                dados[identificador].duplicated().sum()
            ),
            "respostas_repetidas": int(
                dados.drop(columns=[identificador])
                .duplicated().sum()
            )
        }

    def verificar_dominios(self, dados):
        """Identifica códigos inválidos e valores inconsistentes."""
        dominios = {
            "HeartDiseaseorAttack": [0, 1],
            "HighBP": [0, 1],
            "HighChol": [0, 1],
            "CholCheck": [0, 1],
            "Smoker": [0, 1],
            "Stroke": [0, 1],
            "Diabetes": [0, 1, 2],
            "PhysActivity": [0, 1],
            "Fruits": [0, 1],
            "Veggies": [0, 1],
            "HvyAlcoholConsump": [0, 1],
            "AnyHealthcare": [0, 1],
            "NoDocbcCost": [0, 1],
            "GenHlth": range(1, 6),
            "MentHlth": range(31),
            "PhysHlth": range(31),
            "DiffWalk": [0, 1],
            "Sex": [0, 1],
            "Age": range(1, 14),
            "Education": range(1, 7),
            "Income": range(1, 9)
        }

        problemas = {}

        for coluna, valores in dominios.items():
            invalidos = (
                dados[coluna].notna()
                & ~dados[coluna].isin(valores)
            )

            problemas[coluna] = int(invalidos.sum())

        bmi = pd.to_numeric(dados["BMI"], errors="coerce")

        problemas["BMI_nao_positivo"] = int(
            (bmi <= 0).sum()
        )

        problemas["BMI_nao_numerico"] = int(
            (dados["BMI"].notna() & bmi.isna()).sum()
        )

        return problemas

    def verificar_extremos(self, dados):
        """Apresenta valores extremos de BMI para investigação."""
        bmi = pd.to_numeric(dados["BMI"], errors="coerce")

        return {
            "BMI_minimo": bmi.min(),
            "BMI_maximo": bmi.max(),
            "BMI_acima_de_100": int((bmi > 100).sum())
        }
