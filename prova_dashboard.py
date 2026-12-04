import numpy as np
import pandas as pd
import streamlit as st


st.title("Dashboard Faculdade Senac CE")

df = pd.DataFrame({
    "Aluno": ["Otonio", "Thiago", "Fred"],
    "Curso": ["ADS", "SI", "IA"],
    "Semestre": np.array([1, 3, 5]),
})

st.subheader("Cadastro de alunos")
st.dataframe(df)

st.subheader("Semestre por aluno")
st.bar_chart(df, x="Aluno", y="Semestre")
