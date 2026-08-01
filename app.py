
# procoding

import streamlit as st 
import pandas as pd
st.title("Minha web page")
dados= pd.read_csv("dados.csv")
st.write(dados)
# grafico
df = pd.DataFrame(dados)

st.bar_chart(df, x = "vendedor", y = "vendas")
st.image("img.png")

st.map()