import numpy as np
import pandas as pd
import streamlit as st
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import Ridge
from sklearn.metrics import root_mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

st.title("Semaine 2 — Prédiction")

df = pd.read_csv("data/insurance.csv").drop_duplicates()
X, y = df.drop(columns="charges"), df["charges"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

prep = ColumnTransformer([("cat", OneHotEncoder(drop="first"), ["sex", "smoker", "region"])], remainder="passthrough")
model = Pipeline([("prep", prep), ("reg", Ridge())]).fit(X_train, y_train)
rmse = root_mean_squared_error(y_test, model.predict(X_test))

# Formulaire
with st.form("form"):
    age = st.number_input("Âge", 18, 100, 35)
    bmi = st.number_input("IMC", 10.0, 60.0, 28.0)
    children = st.number_input("Enfants", 0, 10, 1)
    sex = st.selectbox("Sexe", ["female", "male"])
    smoker = st.selectbox("Fumeur", ["no", "yes"])
    region = st.selectbox("Région", ["northeast", "northwest", "southeast", "southwest"])
    ok = st.form_submit_button("Prédire")

if ok:
    profil = pd.DataFrame([{"age": age, "sex": sex, "bmi": bmi, "children": children, "smoker": smoker, "region": region}])
    pred = float(model.predict(profil)[0])

    st.success(f"Estimation : **{pred:,.0f} $** (intervalle approx. : **{max(0, pred - rmse):,.0f} $ – {pred + rmse:,.0f} $**, RMSE = {rmse:,.0f} $)")
    st.write("Variables saisies :", profil)
    st.caption("Le statut fumeur et l'IMC/âge pèsent le plus sur l'estimation ; le RMSE indique l'ordre d'erreur moyen du modèle.")