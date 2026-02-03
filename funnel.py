import streamlit as st
import pandas as pd

# Configuration Dashboard
st.set_page_config(page_title="SoluCalc OS - Live", layout="wide")

# CSS pour look "salle de marché"
st.markdown("""
    <style>
    .stMetric { background-color: #f0f2f6; padding: 10px; border-radius: 10px; }
    </style>
    """, unsafe_allow_html=True)

st.title("📊 SoluCalc OS : Pilotage de Production")

# Connexion à ta Google Sheet (Remplacer par ton URL publique)
# Pour le test, on génère des données simulées
def get_data():
    tabs = ['France', 'BE-FR', 'BE-NL', 'Concessions']
    # Simulation de ce que l'app va lire sur ta sheet
    data = [
        ['S+1', 'Hôtel Aix (Fred)', 12, 0.50, 'En cours', 'France'],
        ['S+1', 'Jaouad / Thijs', 50, 0.90, 'En cours', 'Concessions'],
        ['S+2', 'Geoffrey HDF', 40, 0.90, 'En cours', 'Concessions'],
        ['S+1', 'Steven NL Prospect', 15, 0.10, 'En cours', 'BE-NL'],
        ['S+3', 'Chantier Liège', 20, 0.50, 'En cours', 'BE-FR'],
    ]
    df = pd.DataFrame(data, columns=['Semaine', 'Client', 'Volume', 'Probabilité', 'Statut', 'Entité'])
    df['Pondéré'] = df['Volume'] * df['Probabilité']
    return df

df = get_data()

# --- KPI TOP ROW ---
col1, col2, col3, col4 = st.columns(4)

with col1:
    s1_total = df[df['Semaine'] == 'S+1']['Pondéré'].sum()
    st.metric("📦 Production S+1", f"{int(s1_total)} unités")

with col2:
    s2_total = df[df['Semaine'] == 'S+2']['Pondéré'].sum()
    st.metric("🚚 Prévision S+2", f"{int(s2_total)} unités")

with col3:
    total_mois = df['Pondéré'].sum()
    st.metric("💰 Atterrissage Mois (Est.)", f"{int(total_mois)} unités")

with col4:
    # Calcul du taux de confiance moyen du pipe
    confiance = (df['Pondéré'].sum() / df['Volume'].sum()) * 100
    st.metric("🎯 Indice de Confiance", f"{int(confiance)}%")

st.divider()

# --- VUE PAR ENTITÉ ---
c1, c2 = st.columns([2, 1])

with c1:
    st.subheader("Entonnoir de Vente (Volumes Pondérés)")
    chart_data = df.groupby(['Semaine', 'Entité'])['Pondéré'].sum().unstack().fillna(0)
    st.bar_chart(chart_data)

with c2:
    st.subheader("Détail Concessions (Focus Jaouad/HDF)")
    conc_df = df[df['Entité'] == 'Concessions']
    st.table(conc_df[['Client', 'Semaine', 'Volume', 'Probabilité']])

# --- TABLEAU DE RESPONSABILITÉ ---
st.subheader("📋 Liste des Engagements Sales")
st.dataframe(df.sort_values('Semaine'), use_container_width=True)

st.info("💡 Les données S+1 et S+2 sont critiques pour les commandes fournisseurs.")
