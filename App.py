import streamlit as st

st.title("Application de collecte XYZ")

st.write("Entrez les valeurs X, Y et Z")

x = st.number_input("Valeur de X")
y = st.number_input("Valeur de Y")
z = st.number_input("Valeur de Z")

if st.button("OK"):

    st.success("Donnée enregistrée avec succès !")