#dados semiestruturados são aqueles que possuem uma estrutura flexível, ou seja, não seguem um formato rígido como os dados estruturados, mas ainda assim possuem alguma organização. Eles podem ser representados em formatos como JSON, XML ou mesmo em planilhas com colunas e linhas.
#JSON

import pandas as pd

dados_JSON = {
    "nome": ["João", "Maria", "Pedro", "Ana", "Lucas"],
    "idade": [25, 30, 22, 28, 35],
    "cidade": ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Salvador", "Curitiba"]
   
}

df_JSON = pd.DataFrame(dados_JSON)
df_JSON.to_json("dadossemiestruturados.json", orient="records", lines=False)