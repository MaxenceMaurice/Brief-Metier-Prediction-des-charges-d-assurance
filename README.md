# Prédiction des charges d'assurance médicale

Projet « Dev Data IA » (3 semaines, équipes de 3) : prédire la variable cible `charges` à partir de variables démographiques et de santé (`age`, `sex`, `bmi`, `children`, `smoker`, `region`), afin d'améliorer l'estimation des risques et la tarification.

Les explications détaillées (méthodes, interprétations, décisions) se trouvent **dans les notebooks**. Ce README sert à s'y retrouver et à relancer le projet.

## Avancement

| Semaine | Contenu | Notebook | État |
|---|---|---|---|
| 1 | Analyse exploratoire (EDA), hypothèses et insights | `Analyse_univariee_bivariee.ipynb` | ✅ Terminée |
| 2 | Préparation des données + premiers modèles (régression linéaire) | `preparation_et_modelisation_assurance.ipynb` | ✅ Terminée |
| 3 | Pipelines scikit-learn, Ridge / Lasso, optimisation, sauvegarde et script de prédiction | `pipelines_columntransformer.ipynb` | ✅ Terminée |

## Les données

Dataset Kaggle `insurance.csv` : 1 338 lignes, dont 1 doublon supprimé (**1 337 observations conservées**), aucune valeur manquante.

| Variable | Type | Rôle |
|---|---|---|
| `age`, `bmi`, `children` | Numérique | Variable explicative |
| `sex`, `smoker`, `region` | Catégorielle | Variable explicative |
| `charges` | Numérique | **Cible** (coût de l'assurance, en $) |

## Notebooks

### `Analyse_univariee_bivariee.ipynb` : semaine 1
Analyse univariée et bivariée, tests statistiques (ANOVA, p-value), transformation logarithmique de la cible et analyse multivariée.

**Principaux résultats :**
- Le tabagisme est le facteur dominant : les charges moyennes des fumeurs sont environ **3,8 fois** celles des non-fumeurs.
- Corrélations avec les charges : âge 0,30, IMC 0,20, nombre d'enfants 0,07.
- L'effet de l'IMC semble dépendre du statut fumeur (interaction `smoker × bmi`).

### `preparation_et_modelisation_assurance.ipynb` : semaine 2
Contrôle de la qualité des données, traitement des valeurs aberrantes (conservées), feature engineering, découpage train / test (80 % / 20 %), encodage, standardisation et premiers modèles de régression linéaire.

Variables créées : `age_squared`, `is_obese`, `bmi_smoker`, `obese_smoker`.

### `pipelines_columntransformer.ipynb` : semaine 3
1. **Pipelines** : `ColumnTransformer` (standardisation, encodage, variables binaires) et `Pipeline` complet (prétraitement + modèle) ;
2. **Validation croisée** de la régression linéaire (référence et enrichie) ;
3. **Ridge et Lasso** : optimisation de `alpha` avec `GridSearchCV`, sur les données de référence puis enrichies ;
4. **Comparaison** des quatre modèles et analyse des coefficients ;
5. **Sauvegarde** des pipelines complets avec `joblib` et **script de prédiction** `predict.py`.

**Résultats sur le jeu de test :**

| Modèle | Variables | alpha | R² | MAE | RMSE |
|---|---|---|---|---|---|
| Ridge (référence) | 8 | 0,1 | 0,807 | ≈ 4 179 $ | ≈ 5 958 $ |
| Lasso (référence) | 8 | 50 | 0,802 | ≈ 4 224 $ | ≈ 6 028 $ |
| Ridge enrichi | 12 | 1 | 0,909 | ≈ 2 273 $ | ≈ 4 092 $ |
| **Lasso enrichi** | 12 | 10 | **0,909** | **≈ 2 260 $** | **≈ 4 084 $** |

**Modèle recommandé : Lasso enrichi** (10 coefficients actifs sur 12). L'écart avec Ridge enrichi est faible : le feature engineering apporte beaucoup plus que le choix entre Ridge et Lasso.

## Structure du dépôt

```text
.
├── data/
│   ├── insurance.csv                     # Dataset Kaggle
│   └── processed/                        # Données préparées et pipelines de prétraitement (générés)
├── models/                               # Pipelines complets sauvegardés (générés)
│   ├── ridge_baseline.joblib
│   ├── lasso_baseline.joblib
│   ├── ridge_enriched.joblib             # feature engineering + prétraitement + modèle
│   └── lasso_enriched.joblib
├── notebooks/
│   ├── 02_analyse_univariee_bivariee_1.ipynb
│   ├── preparation_et_modelisation_assurance.ipynb
│   └── pipelines_columntransformer.ipynb
├── feature_engineering.py                # Création des variables enrichies (utilisé par les pipelines)
├── predict.py                            # Script de prédiction indépendant
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

**Prérequis :** Python 3.10+ et le fichier `data/insurance.csv`.

Création et activation de l'environnement virtuel :

```bash
# Windows (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

Installation des dépendances :

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

Bibliothèques utilisées : `pandas`, `numpy`, `matplotlib`, `seaborn`, `scipy`, `scikit-learn`, `joblib`, `jupyterlab`.

> Les fichiers `.joblib` dépendent de la version de scikit-learn utilisée pour les créer : utiliser la version indiquée dans `requirements.txt`.

## Exécution

**1. Notebooks.** Lancer Jupyter depuis la racine du projet :

```bash
jupyter lab
```

Exécuter les notebooks **dans l'ordre** (`02`, puis `preparation_et_modelisation_assurance`, puis `pipelines_columntransformer`), cellule par cellule. Le notebook de la semaine 3 crée le dossier `models/`.

**2. Prédiction sans relancer les notebooks.** Une fois les modèles sauvegardés, depuis la racine du projet :

```bash
python predict.py
```

Le script charge les pipelines Ridge et Lasso enrichis, reçoit les six variables d'origine (`age`, `sex`, `bmi`, `children`, `smoker`, `region`), crée automatiquement les variables enrichies et affiche les estimations des deux modèles.

**Reproductibilité :** le découpage train / test et la validation croisée utilisent `random_state=42`.
