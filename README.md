# Prédiction des charges d'assurance médicale

Projet « Dev Data IA » (3 semaines, équipes de 3) : prédire la variable cible `charges` à partir de variables démographiques et de santé (`age`, `sex`, `bmi`, `children`, `smoker`, `region`), afin d'améliorer l'estimation des risques et la tarification.

Les explications détaillées (méthodes, interprétations, décisions) se trouvent **dans les notebooks**. Ce README sert à s'y retrouver et à relancer le projet.

## Avancement

| Semaine | Contenu | Notebook | État |
|---|---|---|---|
| 1 | Analyse exploratoire (EDA), hypothèses et insights | `02_analyse_univariee_bivariee_1.ipynb` | ✅ Terminée |
| 2 | Préparation des données + premier modèle (régression linéaire) | `04_data_preparation.ipynb` | 🔄 En cours |
| 3 | Pipeline scikit-learn complet + optimisation des modèles | à venir | ⏳ À faire |

## Les données

Dataset Kaggle `insurance.csv` : 1 338 lignes, dont 1 doublon supprimé (**1 337 observations conservées**), aucune valeur manquante.

| Variable | Type | Rôle |
|---|---|---|
| `age`, `bmi`, `children` | Numérique | Variable explicative |
| `sex`, `smoker`, `region` | Catégorielle | Variable explicative |
| `charges` | Numérique | **Cible** (coût de l'assurance, en $) |

## Notebooks

### `02_analyse_univariee_bivariee_1.ipynb` : semaine 1
Analyse univariée et bivariée, tests statistiques (ANOVA, p-value), transformation logarithmique de la cible et analyse multivariée.

**Principaux résultats :**
- Le tabagisme est le facteur dominant : les charges moyennes des fumeurs sont environ **3,8 fois** celles des non-fumeurs.
- Corrélations avec les charges : âge 0,30, IMC 0,20, nombre d'enfants 0,07.
- L'effet de l'IMC semble dépendre du statut fumeur (interaction `smoker × bmi`).

### `preparation_et_modelisation_assurance` : semaine 2
1. Contrôle de la qualité des données (doublons, valeurs manquantes) ;
2. Traitement des valeurs aberrantes : **conservées** (situations médicales réelles) ;
3. Feature engineering : `age_squared`, `is_obese`, `bmi_smoker`, `obese_smoker` ;
4. Séparation train / test (80 % / 20 %), avant toute transformation pour éviter la fuite de données ;
5. Encodage (`OneHotEncoder`) et standardisation (`StandardScaler`) via des pipelines `ColumnTransformer` ;
6. Sauvegarde des données préparées et des pipelines dans `data/processed/` ;
7. Premiers modèles : régression linéaire simple (IMC) puis multiple (IMC + fumeur).

**Résultats du premier modèle (jeu de test) :**

| Modèle | R² | MAE |
|---|---|---|
| Régression simple (IMC) | 0,05 | ≈ 9 900 $ |
| Régression multiple (IMC + fumeur) | 0,71 | ≈ 5 600 $ |

## Structure du dépôt

```text
.
├── data/
│   ├── insurance.csv                          # Dataset Kaggle
│   └── processed/                             # Généré par le notebook 04
│       ├── X_train.csv, X_test.csv
│       ├── X_train_enriched.csv, X_test_enriched.csv
│       ├── y_train.csv, y_test.csv
│       └── preprocessing_pipeline*.joblib     # Pipelines sauvegardés
├── notebooks/
│   ├── 02_analyse_univariee_bivariee_1.ipynb  # Semaine 1
│   └── preparation_et_modelisation_assurance  # Semaine 2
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

## Exécution

Lancer Jupyter depuis la racine du projet :

```bash
jupyter lab
```

Puis exécuter les notebooks **dans l'ordre** (`02` puis `04`), cellule par cellule.

- Les chemins sont relatifs au dossier `notebooks/` (les données sont lues dans `../data/`).
- Le notebook `04` crée le dossier `data/processed/`.
- Le découpage train/test utilise `random_state=42` : les résultats sont reproductibles.
