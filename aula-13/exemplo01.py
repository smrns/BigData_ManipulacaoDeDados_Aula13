import pandas as pd 
# Polars é uma biblioteca que trabalha com Multithread. Por isso recomenda-se para trabalhos em larga escala. 
# A tendecia é que seja mais rapida que o pandas, pois o processamento de dados é feito em paralelo.
# https:/polars.rs
import polars as pl
from datetime import datetime #biblioteca que trabalha com tempo

# Pandas - 0:00:18.989110
# Polars - 0:00:07.851261

# Lendo o bolsa familia

try:
    ENDERECO_DADOS = r'../Dados/'

    hora_inicial = datetime.now()
    print(f'Carregando...')

    #df_janeiro = pd.read_csv(ENDERECO_DADOS + '202601_NovoBolsaFamilia.csv', sep=';', encoding='iso-8859-1')
    
    df_janeiro = pl.read_csv(ENDERECO_DADOS + '202601_NovoBolsaFamilia.csv', separator=';', encoding='iso-8859-1')


    print(df_janeiro.head())
    print(df_janeiro.columns) # me informa o nome das colunas
    print(df_janeiro.shape) # me informa o número de linhas e colunas - biblioteca do polars

    hora_final = datetime.now()

    print(f'Tempo de Execução: {hora_final - hora_inicial}')



except Exception as e:
    print(f'Erro ao processar as informações: {e}')