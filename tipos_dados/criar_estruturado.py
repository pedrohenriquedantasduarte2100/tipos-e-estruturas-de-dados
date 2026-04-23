# dados estruturados
#criacao de arquivos estruturados

#pip install OPENPYXL

import pandas as pd

#estrutura de dicionário
dados_planilha = {
    "nome": ["João", "Maria", "Pedro", "Ana", "Lucas"],
    "idade": [25, 30, 22, 28, 35],
    "cidade": ["São Paulo", "Rio de Janeiro", "Belo Horizonte", "Salvador", "Curitiba"]
   
}

df_planilha = pd.DataFrame(dados_planilha)
print(df_planilha)

with pd.ExcelWriter("dadosestruturados.xlsx") as writer:
    df_planilha.to_excel(writer, sheet_name="planilha estruturada", index=0)
    

