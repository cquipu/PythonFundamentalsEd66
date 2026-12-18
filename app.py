import streamlit as st

st.title("Especiliación en Python for Analytics")
st.sidebar.title("Parámetros")
st.write("Elaborado por: Edson Huillca")

modulo= st.sidebar.selectbox("Seleccione un módulo",["Listas", "Arreglos","Funciones", "POO"])

if modulo == "Listas":
  st.write("Te encuentras en el modulo de Listas")
  valor_inicial = st.number_input("Ingresa el valor inicial de tu lista", value=0)
  valor_final = st.number_input("Ingresa el valor final de tu lista", value=0)
  lista=list(range(valor_inicial,valor_final))
  st.write(lista)

elif modulo == "Arreglos":
  st.write("Te encuentras en el modulo de Arreglos")
elif modulo == "Funciones":
  st.write("Te encuentras en el modulo de Funciones")
else:
  st.write("Te encuentras en el modulo de POO")
