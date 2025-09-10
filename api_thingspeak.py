import streamlit as st
import requests
import pandas as pd

# Dados do canal
channel_id = "2943258"
api_key = "G3BDQS6I5PRGFEWR"
results = 100

# URL da API ThingSpeak
url = f"https://api.thingspeak.com/channels/{channel_id}/feeds.json?api_key={api_key}&results={results}"

def get_data():
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        feeds = data['feeds']
       
        # Monta uma lista de dicionários para transformar em DataFrame
        lista_dados = []
        for feed in feeds:
            linha = {"created_at": feed["created_at"]}
            for i in range(1, 9):
                field_key = f'field{i}'
                linha[field_key] = feed.get(field_key, None)
            lista_dados.append(linha)
       
        df = pd.DataFrame(lista_dados)
        return df
    else:
        st.error(f"Erro ao acessar API: {response.status_code}")
        return None

def main():
    st.title("Dados do Canal ThingSpeak")
   
    df = get_data()
    if df is not None:
        st.write("Dados mais recentes:")
        st.dataframe(df)  # Exibe tabela interativa
       
        # Exemplo de gráfico simples do Field1, se quiser
        if 'field1' in df.columns and df['field1'].notnull().any():
            df['field1'] = pd.to_numeric(df['field1'], errors='coerce')  # converte para número
            st.line_chart(df.set_index('created_at')['field1'])

if __name__ == "__main__":
    main()
