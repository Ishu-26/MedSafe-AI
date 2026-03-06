def calculate_risk(symptoms, side_effect_score):

    risk = side_effect_score

    symptoms = symptoms.lower()

    if "chest pain" in symptoms:
        risk += 40

    if "breathing problem" in symptoms:
        risk += 40

    if "fainting" in symptoms:
        risk += 30

    if risk > 100:
        risk = 100

    if risk < 30:
        level = "LOW"

    elif risk < 70:
        level = "MEDIUM"

    else:
        level = "HIGH"

    return risk, level