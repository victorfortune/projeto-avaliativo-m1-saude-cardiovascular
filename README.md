# Projeto Avaliativo M1 - Saúde Cardiovascular

## Sobre o projeto

Projeto Avaliativo Final do Módulo 01 do curso de Desenvolvimento de IA para Análise Preditiva, Turma 05, SC TEC.

## Autor

Victor da Silva Teixeira

## Objetivo

Desenvolver uma pipeline orientada a objetos em Python para inspeção, limpeza, tratamento e preparação de dados de saúde cardiovascular, garantindo qualidade, integridade e reprodutibilidade dos dados destinados à análise preditiva.

## Tecnologias utilizadas

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Git e GitHub

## Estrutura do projeto

```text
projeto-avaliativo-m1-saude-cardiovascular/
├── dados/
│   ├── brutos/
│   │   └── Dataset_indicadores_cardiovasculares.csv
│   └── processados/
│       ├── treino.csv
│       └── teste.csv
├── pipeline_limpeza/
│   ├── leitor.py
│   ├── validador.py
│   ├── visualizador.py
│   ├── limpador.py
│   ├── divisor.py
│   ├── tratador.py
│   └── exportador.py
├── saidas/
│   ├── graficos/
│   └── pipeline.log
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

Os dados processados, gráficos e logs são gerados durante a execução da pipeline.

## Arquitetura orientada a objetos

| Classe | Responsabilidade |
|---|---|
| LeitorDados | Carregamento do arquivo CSV |
| ValidadorDados | Inspeção e identificação de inconsistências |
| VisualizadorDados | Geração de gráficos exploratórios |
| LimpadorDados | Remoção de duplicatas e correção de valores inválidos |
| DivisorDados | Separação estratificada em treino e teste |
| TratadorDados | Tratamento de valores ausentes |
| ExportadorDados | Exportação dos dados processados |

O arquivo main.py integra as sete classes e coordena a execução da pipeline.

## Fluxo da pipeline

1. Leitura dos dados originais.
2. Inspeção e validação.
3. Geração de gráficos exploratórios.
4. Remoção de registros duplicados.
5. Conversão de valores inválidos em valores ausentes.
6. Divisão estratificada em treino e teste.
7. Ajuste dos valores de preenchimento utilizando somente o conjunto de treino.
8. Aplicação do tratamento nos dois conjuntos.
9. Exportação dos arquivos CSV.
10. Registro das operações em logs.

## Metodologia de limpeza

- Remoção de registros integralmente duplicados.
- Preservação de registros com IDs distintos.
- Identificação de códigos inválidos na variável HighBP.
- Identificação de categorias inválidas na variável Age.
- Conversão de valores de BMI menores ou iguais a zero em valores ausentes.
- Identificação e contabilização de valores extremos de BMI superiores a 100.

## Tratamento de valores ausentes

Os valores de preenchimento são calculados exclusivamente a partir do conjunto de treino e posteriormente aplicados ao conjunto de teste, evitando vazamento de informações durante a imputação.

Valores obtidos na execução:

| Variável | Valor de preenchimento |
|---|---:|
| BMI | 27 |
| MentHlth | 0 |
| PhysHlth | 0 |
| HighBP | 0 |
| Age | 9 |

## Resultados da limpeza

| Indicador | Quantidade |
|---|---:|
| Registros originais | 254880 |
| Colunas | 23 |
| Duplicatas removidas | 1200 |
| HighBP inválidos após deduplicação | 650 |
| Age inválidos após deduplicação | 400 |
| BMI menores ou iguais a zero | 200 |
| BMI superiores a 100 | 500 |
| Registros finais | 253680 |

## Divisão dos dados

A divisão foi realizada de maneira estratificada, considerando a variável alvo HeartDiseaseorAttack.

- Treino: 80%
- Teste: 20%
- Random state: 42

| Indicador | Treino | Teste |
|---|---:|---:|
| Registros | 202944 | 50736 |
| Colunas | 23 | 23 |
| Valores ausentes | 0 | 0 |
| Classe negativa | 90,5816% | 90,5807% |
| Classe positiva | 9,4184% | 9,4193% |

Não foram encontrados IDs compartilhados entre os conjuntos de treino e teste.

## Visualização dos dados

A pipeline gera três gráficos exploratórios:

- Distribuição da variável alvo.
- Distribuição do índice de massa corporal (BMI).
- Distribuição das categorias de idade.

Os gráficos são armazenados em saidas/graficos/.

## Instalação

Clone o repositório:

```bash
git clone https://github.com/victorfortune/projeto-avaliativo-m1-saude-cardiovascular.git
cd projeto-avaliativo-m1-saude-cardiovascular
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

Ambiente utilizado no desenvolvimento: Python 3.14.2.

## Execução

Execute na raiz do projeto:

```bash
python main.py
```

Em ambientes Linux sem interface gráfica, como o GitHub Codespaces:

```bash
MPLBACKEND=Agg python main.py
```

## Arquivos gerados

- dados/processados/treino.csv
- dados/processados/teste.csv
- saidas/graficos/01_variavel_alvo.png
- saidas/graficos/02_distribuicao_bmi.png
- saidas/graficos/03_categorias_idade.png
- saidas/pipeline.log

## Limitações metodológicas

Os 500 registros com BMI superior a 100 foram identificados e contabilizados, mas preservados na base processada.

Esses valores podem representar inconsistências e devem ser investigados antes da utilização dos dados em modelos preditivos.

A variável alvo apresenta desbalanceamento entre as classes. A estratificação preserva essa distribuição, mas não corrige o desbalanceamento.

O identificador id_registro_didatico deve ser excluído das variáveis preditoras em uma futura etapa de modelagem.

O projeto possui finalidade acadêmica e não constitui uma ferramenta de diagnóstico médico.

## Etapas de desenvolvimento

- [x] Leitura dos dados
- [x] Inspeção e validação
- [x] Visualização gráfica
- [x] Limpeza e tratamento
- [x] Divisão em treino e teste
- [x] Exportação dos dados
- [x] Logs de execução
- [x] Documentação
- [x] Testes de integridade
- [x] Validação de reprodutibilidade em ambiente independente
- [x] Revisão final e integração na branch main

## Controle de versão

O desenvolvimento utiliza Git e GitHub, com organização em branches:

- main: versão principal.
- develop: integração das funcionalidades.
- feature/inspecao: leitura, inspeção e visualização.
- feature/limpeza: limpeza, tratamento e integração da pipeline.

## Uso de inteligência artificial

O ChatGPT foi utilizado como ferramenta de apoio ao planejamento, aprendizado, desenvolvimento, depuração e documentação do projeto.

## Status

Pipeline implementada, integrada à branch main e validada em ambiente virtual independente. Todos os testes de integridade foram aprovados.
## 🔄 Reprodutibilidade

Para reproduzir os resultados deste projeto:

- Utilize a versão do Python compatível com as dependências.
- Instale as bibliotecas necessárias.
- Mantenha o conjunto de dados original disponível.
- Execute o arquivo `main.py`.
- Confira os resultados e os logs gerados pela aplicação.

