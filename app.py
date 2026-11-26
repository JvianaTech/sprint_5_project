import streamlit as st
import pandas as pd
import plotly.express as px

#lendo os dados
car_data = pd.read_csv(r'c:\Users\Cleyton\Desktop\sprint_5_project\vehicles.csv')

#criando cabeçalho
st.header('Análise de veículos')

#criando botão para histograma
hist_button = st.button('Criar histograma')

if hist_button: #se clicar no botão
    st.write('Criando um histograma para o conjunto de dados de anúncios de vendas de carros') #imprime mensagem

    #cria um histograma
    fig = px.histogram(car_data, x='odometer') 

    #cria um gráfico plotly interativo
    st.plotly_chart(fig,use_container_width=True)


#criando botão para gráfico de dispersão
scatter_button = st.button('Criar gráfico de dispersão')

if scatter_button: #se clicar no botão
    st.write('Criando um gráfico de dispersão para o conjunto de dados de anúncios de vendas de carros') #imprime mensagem

    #cria gráfico de dispersão
    fig = px.scatter(car_data, x='odometer', y='price')

    #cria gráfico interativo
    st.plotly_chart(fig, use_container_width=True)


