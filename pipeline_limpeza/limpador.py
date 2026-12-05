import pandas as pd
from pipeline_limpeza.limpador import LimpadorDados

df = pd.read_csv("dados/brutos/Dataset_indicadores_cardiovasculares.csv")

limpador = LimpadorDados(df)

df_limpo, relatorio = limpador.executar()

print(relatorio)
print(df_limpo.shape)
print(df_limpo.isna().sum())
