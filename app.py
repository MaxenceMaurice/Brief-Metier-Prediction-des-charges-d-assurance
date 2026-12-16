import streamlit as st

st.set_page_config(
    page_title="Assurance Médicale — Semaines 1 & 2",
    page_icon="🏥",
    layout="wide",
)

st.title("🏥 Prédiction des charges d'assurance médicale")
st.markdown(
    """
    Bienvenue dans l'application de suivi du brief **Assurance médicale**.
    Utilisez le menu latéral (ou les liens ci-dessous) pour naviguer entre les deux semaines :

    * **Exploration** : mini-dashboard interactif avec filtres, statistiques descriptives,
      distributions univariées/bivariées, corrélations et détection des valeurs atypiques.
    * **Prédiction** : formulaire utilisateur, estimation des charges avec intervalle
      approximatif (`± RMSE`), récapitulatif des variables saisies et explication simple de l'estimation.
    """
)

col1, col2 = st.columns(2)
with col1:
    st.info("** Exploration**")
with col2:
    st.success("**Prédiction**")