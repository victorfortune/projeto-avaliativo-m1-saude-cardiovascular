import logging
from pathlib import Path
from pprint import pformat
from contextlib import redirect_stdout
from io import StringIO

from pipeline_limpeza.leitor import LeitorDados
from pipeline_limpeza.validador import ValidadorDados
from pipeline_limpeza.visualizador import VisualizadorDados
from pipeline_limpeza.limpador import LimpadorDados
from pipeline_limpeza.divisor import DivisorDados
from pipeline_limpeza.tratador import TratadorDados
from pipeline_limpeza.exportador import ExportadorDados


def main():
    Path("saidas").mkdir(exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(
                "saidas/pipeline.log",
                mode="w",
                encoding="utf-8"
            ),
            logging.StreamHandler()
        ]
    )

    logging.info("Iniciando pipeline cardiovascular")

    caminho = (
        "dados/brutos/"
        "Dataset_indicadores_cardiovasculares.csv"
    )

    # 1. Leitura
    dados = LeitorDados(caminho).carregar()
    logging.info("Base original: %s", dados.shape)

    # 2. Inspecao
    buffer = StringIO()
    with redirect_stdout(buffer):
        ValidadorDados().inspecionar(dados)
    logging.info("Inspecao:\n%s", buffer.getvalue())

    # 3. Visualizacao
    VisualizadorDados().gerar_todos(dados)
    logging.info("Graficos exploratorios gerados")

    # 4. Limpeza
    dados_limpos, relatorio = LimpadorDados(dados).executar()
    logging.info("Limpeza:\n%s", pformat(relatorio))

    # 5. Divisao estratificada
    treino, teste = DivisorDados().executar(dados_limpos)

    # 6. Tratamento sem vazamento de dados
    tratador = TratadorDados()

    treino, relatorio_treino = tratador.ajustar_transformar(treino)
    teste, relatorio_teste = tratador.transformar(teste)

    logging.info("Tratamento treino: %s", relatorio_treino)
    logging.info("Tratamento teste: %s", relatorio_teste)
    logging.info("Valores de preenchimento: %s",
                 tratador.valores_preenchimento)

    # 7. Validacao final
    assert treino.isna().sum().sum() == 0
    assert teste.isna().sum().sum() == 0

    assert len(treino) + len(teste) == len(dados_limpos)

    ids_compartilhados = set(
        treino["id_registro_didatico"]
    ) & set(
        teste["id_registro_didatico"]
    )

    assert len(ids_compartilhados) == 0

    # 8. Exportacao
    arquivos = ExportadorDados().executar(treino, teste)

    logging.info("Arquivos exportados: %s", arquivos)
    logging.info("Dimensoes treino: %s", treino.shape)
    logging.info("Dimensoes teste: %s", teste.shape)
    logging.info("IDs compartilhados: %s", len(ids_compartilhados))
    logging.info("Pipeline concluida com sucesso")


if __name__ == "__main__":
    main()
