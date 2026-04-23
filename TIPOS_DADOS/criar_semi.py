import pandas as pd

dados_json = {
    "Nome": ["Ana","Carlos","Jessica","Rodrigo","Marcel"],
    "Idade":[23,41,66,12,21],
    "Cidade": ["Help City","Garulhos","Sao Paulo","Gotham City","INFERNO"]
}

df_json = pd.DataFrame(dados_json)

df_json.to_json("dadosSemi.json", orient="records", lines=False)