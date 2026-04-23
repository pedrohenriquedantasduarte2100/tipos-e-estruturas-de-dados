import pandas as pd

df_excel = pd.read_excel("tipos_dados/dadosestruturados.xlsx", sheet_name="planilha estruturada")
print(df_excel)