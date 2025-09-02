import pandas as pd
import requests

url = 'https://mindicador.cl/api/uf'
response = requests.get(url)
data = response.json()
df_uf = pd.DataFrame(data['serie'])
print(df_uf.head())