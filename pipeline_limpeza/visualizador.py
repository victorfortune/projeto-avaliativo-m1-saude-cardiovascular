from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd


class VisualizadorDados:
    """Responsável pela geração dos gráficos exploratórios."""

    def __init__(self, pasta="saidas/graficos"):
        """Define e cria a pasta de saída dos gráficos."""
        self.pasta = Path(pasta)
        self.pasta.mkdir(parents=True, exist_ok=True)

    def salvar(self, figura, nome):
        """Salva uma figura em PNG e libera a memória."""
        figura.tight_layout()
        figura.savefig(self.pasta / nome, dpi=150)
        plt.close(figura)

    def grafico_alvo(self, dados):
        """Apresenta a distribuição da variável alvo."""
        alvo = pd.to_numeric(
            dados["HeartDiseaseorAttack"],
            errors="coerce"
        )

        contagem = alvo.value_counts().reindex(
            [0, 1], fill_value=0
        )

        fig, ax = plt.subplots(figsize=(8, 5))

        ax.bar(
            ["Sem relato", "Com relato"],
            contagem.values,
            color=["#247BA0", "#D1495B"]
        )

        ax.set_title("Distribuição da variável alvo")
        ax.set_ylabel("Quantidade de registros")
        ax.bar_label(ax.containers[0])
        ax.margins(y=0.15)

        self.salvar(fig, "01_variavel_alvo.png")

    def grafico_bmi(self, dados):
        """Apresenta a distribuição dos valores de BMI."""
        bmi = pd.to_numeric(
            dados["BMI"], errors="coerce"
        ).dropna()

        bmi = bmi[
            ~bmi.isin([float("inf"), float("-inf")])
        ]

        fig, ax = plt.subplots(figsize=(8, 5))

        ax.hist(
            bmi,
            bins=40,
            color="#2A9D8F",
            edgecolor="white"
        )

        ax.set_title("Distribuição do BMI")
        ax.set_xlabel("Índice de massa corporal")
        ax.set_ylabel("Frequência")

        self.salvar(fig, "02_distribuicao_bmi.png")

    def grafico_idade(self, dados):
        """Apresenta a frequência das categorias de idade."""
        idade = pd.to_numeric(
            dados["Age"], errors="coerce"
        )

        contagem = idade.value_counts().reindex(
            range(1, 14), fill_value=0
        )

        fig, ax = plt.subplots(figsize=(10, 5))

        ax.bar(
            contagem.index,
            contagem.values,
            color="#457B9D"
        )

        ax.set_title("Distribuição das categorias de idade")
        ax.set_xlabel("Categoria de idade")
        ax.set_ylabel("Quantidade de registros")
        ax.set_xticks(range(1, 14))

        self.salvar(fig, "03_categorias_idade.png")

    def gerar_todos(self, dados):
        """Executa a geração dos três gráficos."""
        self.grafico_alvo(dados)
        self.grafico_bmi(dados)
        self.grafico_idade(dados)
