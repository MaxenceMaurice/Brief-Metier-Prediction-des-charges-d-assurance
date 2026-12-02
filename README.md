# Prédiction des Charges d'Assurance Médicale — Semaine 1 (EDA)

Projet « Dev Data IA » (3 semaines, équipes de 3) visant à anticiper la variable cible `charges` à partir de variables démographiques et de santé (`age`, `sex`, `bmi`, `children`, `smoker`, `region`) afin d'optimiser l'estimation des risques et la tarification.

> **Jalons du projet :**
> * **Semaine 1 (actuelle) : Analyse exploratoire des données (EDA)** + Présentation 
> * **Semaine 2 :** Data preparation + 1er modèle (baseline régression linéaire) + Présentation 
> * **Semaine 3 :** Pipeline scikit-learn + optimisation des modèles + Présentation 

---

## Sommaire

1. [Contexte et objectifs de la Semaine 1](#1-contexte-et-objectifs-de-la-semaine-1)
2. [Structure du dépôt](#2-structure-du-dépôt)
3. [Installation et prérequis](#3-installation-et-prérequis)
4. [Exécution](#4-exécution)

---

## 1. Contexte et objectifs de la Semaine 1

L'objectif de cette première semaine est d'explorer le dataset Kaggle (`insurance.csv`, environ 1 338 lignes) pour comprendre la qualité des données, identifier les facteurs influençant `charges` et poser des hypothèses solides pour la modélisation.

### Fonctionnalités 
* **Prise en main du dataset :** chargement, typage, recherche de valeurs manquantes et de doublons, premières distributions.
* **Analyse univariée et bivariée :** histogrammes/boxplots, corrélations numériques avec la cible, comparaisons clés (`charges` vs `smoker`, `charges` vs `bmi`, `charges` vs `age`).
* **Hypothèses & insights :** 5 à 10 constats métier argumentés (graphiques + conclusions) et identification des risques (outliers, asymétrie / *skewness*, variables catégorielles, etc.).

---

## 2. Structure du dépôt

```text
.
├── data/
│   └── insurance.csv                 # Dataset Kaggle
├── notebooks/                        # Notebook                 
├── .gitignore
├── requirements.txt
└── README.md

```
---

## 3. Installation et prérequis

### Prérequis
* Python 3.10+ (environnement virtuel .venv recommandé)
* Fichier data/insurance.csv placé à la racine du dossier data/

### Création et activation de l'environnement virtuel

#### Windows (PowerShell) :

```
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS / Linux (Bash / Zsh) :

```
python3 -m venv .venv
source .venv/bin/activate
```

#### Installation des dépendances

Bibliothèques utilisées dans le notebook d'EDA et recommandées pour la suite :

```
pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Exécution

#### Lancer Jupyter / VS Code sur le notebook EDA depuis la racine du projet :

```
jupyter lab
# ou
jupyter notebook
```