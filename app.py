import streamlit as st
import pandas as pd
import plotly.express as px
import os
from datetime import datetime

# Configuration de la page
st.set_page_config(page_title="Observatoire des Prix Yaoundé", layout="wide")

# Fichier de stockage local (simulé pour le TP, idéalement une DB SQL)
DATA_FILE = "prix_data.csv"

def load_data():
    if os.path.exists(DATA_FILE):
        return pd.read_csv(DATA_FILE)
    return pd.DataFrame(columns=["Date", "Marché", "Denrée", "Prix", "Unité"])

def save_data(df):
    df.to_csv(DATA_FILE, index=False)

# --- INTERFACE ---
st.title("📊 Observatoire de l'Évolution des Prix des Denrées - Yaoundé")

menu = ["Collecte de Données", "Analyse Descriptive"]
choice = st.sidebar.selectbox("Navigation", menu)

if choice == "Collecte de Données":
    st.header("📥 Enregistrement d'un nouveau relevé")
    
    with st.form("form_collecte"):
        col1, col2 = st.columns(2)
        with col1:
            marche = st.selectbox("Marché", ["Mfoundi", "Mokolo", "Etoudi", "Biyem-Assi", "Melen"])
            denree = st.selectbox("Denrée", ["Riz (sac 25kg)", "Huile Raffinée (1L)", "Sucre (1kg)", "Tomate (panier)", "Oignon (sac)"])
        with col2:
            prix = st.number_input("Prix constaté (FCFA)", min_value=0, step=25)
            unite = st.text_input("Unité de mesure", value="Unité standard")
            
        submitted = st.form_submit_button("Enregistrer les données")
        
        if submitted:
            new_data = {
                "Date": datetime.now().strftime("%Y-%m-%d"),
                "Marché": marche,
                "Denrée": denree,
                "Prix": prix,
                "Unité": unite
            }
            df = load_data()
            df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
            save_data(df)
            st.success("Données enregistrées avec succès !")

elif choice == "Analyse Descriptive":
    st.header("📈 Visualisation et Analyse")
    df = load_data()
    
    if not df.empty:
        # Métriques simples
        avg_price = df['Prix'].mean()
        st.metric("Prix Moyen Global", f"{avg_price:,.0f} FCFA")
        
        # Graphique 1 : Evolution par denrée
        fig_line = px.line(df, x="Date", y="Prix", color="Denrée", title="Évolution des prix dans le temps")
        st.plotly_chart(fig_line, use_container_width=True)
        
        # Graphique 2 : Comparaison par marché
        fig_bar = px.bar(df, x="Marché", y="Prix", color="Denrée", barmode="group", title="Comparaison des prix entre marchés")
        st.plotly_chart(fig_bar, use_container_width=True)
        
        # Tableau de données
        st.subheader("Données brutes")
        st.dataframe(df)
    else:
        st.info("Aucune donnée disponible pour l'analyse.")
