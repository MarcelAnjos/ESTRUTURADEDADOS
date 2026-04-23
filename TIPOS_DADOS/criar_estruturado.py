#DADOS ESTRUTURADOS
#CRIACAO DE ARQUIVOS ESTRUTURADOS

import pandas as pd

#Estrutura de Dicionario
dados_planilha = {
    "Nome": ["Ana","Carlos","Jessica","Rodrigo","Marcel"],
    "Idade":[23,41,66,12,21],
    "Cidade": ["Help City","Garulhos","Sao Paulo","Gotham City","INFERNO"]
}

df_planilha = pd.DataFrame(dados_planilha)

with pd.ExcelWriter("dadosEstruturados.xlsx") as writer:
    df_planilha.to_excel(writer, sheet_name="Planilha Estruturada", index=0)