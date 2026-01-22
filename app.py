import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="NewsSense", layout="wide")

# Explication du score
with st.expander("Comment lire ce tableau ?"):
    st.markdown("""
    ### Explication rapide

    - **Score de sentiment** :
        - Allant de -1 (très négatif) à +1 (très positif).
        - Calculé à partir du texte du titre avec une analyse de sentiment (`TextBlob`).
        - 0.0 = neutre.
    
    - **Barre de couleur** :
        - Rouge = très négatif
        - Orange = neutre
        - Vert = positif

    - **Titres à risque** :
        - Détectés si le titre contient plus de 2 mots jugés alarmistes.
        - Affichés seulement si “Titres à risque” est coché.
    """)

# Style compatible clair / sombre
st.markdown("""
    <style>
    .title {
        text-align: center;
        font-size: 40px;
        font-weight: bold;
        color: var(--text-color);
        margin-bottom: 1rem;
    }
    .positive { color: var(--green); font-weight: bold; }
    .negative { color: var(--red); font-weight: bold; }
    .neutral  { color: var(--secondary-text-color); font-weight: bold; }
    .danger-box {
        background-color: rgba(255, 0, 0, 0.08);
        padding: 0.5rem;
        border-radius: 8px;
        border-left: 6px solid var(--red);
        color: var(--text-color);
    }
    .article-box {
        padding: 1rem;
        margin-bottom: 1rem;
        background: var(--background-color);
        border-radius: 10px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.05);
        color: var(--text-color);
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">NewsSense - Détecteur de titres alarmistes</div>', unsafe_allow_html=True)

# Chargement des données
df = pd.read_csv("data/articles.csv")

# Filtres
with st.sidebar:
    st.title("Filtres")
    min_score, max_score = st.slider("Filtrer par score", -1.0, 1.0, (-1.0, 1.0), 0.1)
    selected_sources = st.multiselect("Sources", options=df["source"].unique(), default=list(df["source"].unique()))
    show_alerts = st.checkbox("Seulement les titres à risque", value=False)

filtered_df = df[
    (df["score"] >= min_score) &
    (df["score"] <= max_score) &
    (df["source"].isin(selected_sources))
]
if show_alerts:
    filtered_df = filtered_df[filtered_df["alert"] == True]

# Graphique
st.subheader("Distribution des sentiments")
fig = px.histogram(filtered_df, x="score", nbins=20, color_discrete_sequence=["#3498db"])
st.plotly_chart(fig, use_container_width=True)

st.subheader("Liste des articles")

for index, row in filtered_df.iterrows():
    sentiment_class = (
        "positive" if row["score"] > 0.2 else
        "negative" if row["score"] < -0.2 else
        "neutral"
    )
    
    alert_html = ""
    if row["alert"]:
        alert_html = "<div class='danger-box'>Titre potentiellement alarmiste détecté.</div>"

    score_color = "#2ecc71" if row["score"] > 0 else "#e74c3c"
    score_bar = f"""
    <div style='margin-top: 10px; background: #ddd; border-radius: 20px; height: 15px; width: 100%;'>
      <div style='width: {abs(row["score"]*100)}%; background: {score_color}; height: 100%; border-radius: 20px;'></div>
    </div>
    """

    st.markdown(f"""
    <div class='article-box'>
        <h4>{row['titre']}</h4>
        <p><strong>Source :</strong> {row['source']}</p>
        <p><strong>Score :</strong> <span class="{sentiment_class}">{row['score']:.2f}</span></p>
        {score_bar}
        {alert_html}
    </div>
    """, unsafe_allow_html=True)
