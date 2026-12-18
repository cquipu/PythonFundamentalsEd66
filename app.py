import streamlit as st

st.title("Especiliación en Python for Analytics")
st.sidebar.title("Parámetros")
st.write("Elaborado por: Edson Huillca")

modulo= st.sidebar.selectbox("Seleccione un módulo",["Listas", "Arreglos","Funciones", "POO"])

if modulo == "Listas":
  st.write("Te encuentras en el modulo de Listas")
elif modulo == "Arreglos":
  st.write("Te encuentras en el modulo de Arreglos")
elif modulo == "Funciones":
  st.write("Te encuentras en el modulo de Funciones")
else:
  st.write("Te encuentras en el modulo de POO")
