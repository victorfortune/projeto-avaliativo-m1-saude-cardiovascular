from sklearn.model_selection import train_test_split


class DivisorDados:
    """Responsavel pela divisao dos dados em treino e teste."""

    def __init__(self, test_size=0.2, random_state=42):
        self.test_size = test_size
        self.random_state = random_state

    def executar(self, df):
        treino, teste = train_test_split(
            df,
            test_size=self.test_size,
            random_state=self.random_state,
            stratify=df["HeartDiseaseorAttack"]
        )

        return treino.copy(), teste.copy()
