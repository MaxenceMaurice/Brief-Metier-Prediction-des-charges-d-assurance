import pandas as pd
import joblib
from pathlib import Path
from sklearn.model_selection import train_test_split


# Chemins vers les fichiers du projet
BASE_DIR = Path(__file__).resolve().parent
MODELS_DIR = BASE_DIR / "models"
DATA_PATH = BASE_DIR / "data" / "insurance.csv"


def predire_charges(client):
    """
    Prédit les charges d'assurance avec les modèles
    Ridge et Lasso enrichis.
    """

    # Chargement des pipelines sauvegardés
    ridge = joblib.load(
        MODELS_DIR / "ridge_enriched.joblib"
    )

    lasso = joblib.load(
        MODELS_DIR / "lasso_enriched.joblib"
    )

    # Conversion des données du client en DataFrame
    donnees = pd.DataFrame([client])

    # Prédictions
    prediction_ridge = ridge.predict(donnees)[0]
    prediction_lasso = lasso.predict(donnees)[0]

    return {
        "Ridge enrichi": prediction_ridge,
        "Lasso enrichi": prediction_lasso
    }


if __name__ == "__main__":

    # Chargement du dataset
    df = pd.read_csv(DATA_PATH)

    # Suppression des doublons
    df = df.drop_duplicates().reset_index(drop=True)

    # Séparation des variables explicatives et de la cible
    X = df.drop(columns=["charges"])
    y = df["charges"]

    # Reproduction de la séparation initiale
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    # Sélection du premier client du jeu de test
    client = X_test.iloc[0].to_dict()
    charges_reelles = y_test.iloc[0]

    # Prédictions des deux modèles
    predictions = predire_charges(client)

    # Affichage du profil du client
    print("\n--- PROFIL DU CLIENT ---")
    print(f"Source : jeu de test")
    print(f"Index : {X_test.index[0]}")

    for variable, valeur in client.items():
        print(f"{variable} : {valeur}")

    # Affichage des charges réelles
    print("\n--- CHARGES RÉELLES ---")
    print(f"{charges_reelles:,.2f} $")

    # Comparaison des prédictions
    print("\n--- COMPARAISON DES PRÉDICTIONS ---")

    erreurs = {}

    for modele, montant in predictions.items():

        # Calcul de l'erreur absolue
        erreur = abs(charges_reelles - montant)
        erreurs[modele] = erreur

        print(f"\n{modele}")
        print(f"Prédiction : {montant:,.2f} $")
        print(f"Erreur absolue : {erreur:,.2f} $")

    # Identification du modèle le plus précis
    # pour cette observation
    meilleur_modele = min(erreurs, key=erreurs.get)

    print("\n--- CONCLUSION ---")
    print(
        f"Modèle le plus précis pour ce client : "
        f"{meilleur_modele}"
    )
    print(
        f"Erreur absolue minimale : "
        f"{erreurs[meilleur_modele]:,.2f} $"
    )