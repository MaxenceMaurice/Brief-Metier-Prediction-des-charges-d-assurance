import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit as st

st.title("Semaine 1 — Exploration")

df = pd.read_csv("data/insurance.csv").drop_duplicates()

# Filtres 
smoker = st.multiselect("Fumeur", df["smoker"].unique(), default=df["smoker"].unique())
region = st.multiselect("Région", df["region"].unique(), default=df["region"].unique())
df_f = df[df["smoker"].isin(smoker) & df["region"].isin(region)]

st.metric("Lignes / Charges moyennes", f"{len(df_f)} lignes — {df_f['charges'].mean():,.0f} $")

# Stats + 2 graphiques côte à côte
st.dataframe(df_f.describe().round(1))

c1, c2 = st.columns(2)
with c1:
    fig, ax = plt.subplots()
    sns.boxplot(data=df_f, x="smoker", y="charges", ax=ax)
    st.pyplot(fig)
with c2:
    fig, ax = plt.subplots()
    sns.scatterplot(data=df_f, x="age", y="charges", hue="smoker", ax=ax)
    st.pyplot(fig)

# Valeurs atypiques (IQR) + corrélation
q1, q3 = df_f["charges"].quantile([0.25, 0.75])
seuil = q3 + 1.5 * (q3 - q1)
st.write(f"Valeurs atypiques (> {seuil:,.0f} $) : **{(df_f['charges'] > seuil).sum()}**")

corr = df_f.assign(smoker_num=(df_f["smoker"] == "yes").astype(int))[
    ["age", "bmi", "children", "smoker_num", "charges"]
].corr().round(2)
fig, ax = plt.subplots(figsize=(5, 3))
sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
st.pyplot(fig)