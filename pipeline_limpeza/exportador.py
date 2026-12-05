from pathlib import Path


class ExportadorDados:
    """Responsavel pela exportacao dos dados processados."""

    def __init__(self, diretorio="dados/processados"):
        self.diretorio = Path(diretorio)
        self.diretorio.mkdir(parents=True, exist_ok=True)

    def exportar(self, df, nome_arquivo):
        caminho = self.diretorio / nome_arquivo
        df.to_csv(caminho, index=False)
        return caminho

    def executar(self, treino, teste):
        arquivos = {
            "treino": self.exportar(treino, "treino.csv"),
            "teste": self.exportar(teste, "teste.csv")
        }

        return arquivos
