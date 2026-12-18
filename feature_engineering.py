def enrichir_donnees(data):
    """
    Création des variables supplémentaires
    utilisées par les modèles enrichis.
    """

    data = data.copy()

    # Effet non linéaire de l'âge
    data["age_squared"] = data["age"] ** 2

    # Indicateur d'obésité
    data["is_obese"] = (data["bmi"] >= 30).astype(int)

    # Indicateur de tabagisme
    smoker_num = (data["smoker"] == "yes").astype(int)

    # Interaction IMC et tabagisme
    data["bmi_smoker"] = data["bmi"] * smoker_num

    # Interaction obésité et tabagisme
    data["obese_smoker"] = data["is_obese"] * smoker_num

    return data
