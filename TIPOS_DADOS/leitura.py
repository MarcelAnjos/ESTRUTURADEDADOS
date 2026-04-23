import pandas as pd

df_excel = pd.read_excel("TIPOS_DADOS/dadosEstruturados.xlsx", sheet_name="Planilha Estruturada")

print(df_excel)  