def analyze_symptoms(symptoms,experience):

    symptoms = symptoms.lower()
    experience = experience.lower()

    advice = []
    risk_flag = False

    # Disease symptoms
    if "fever" in symptoms:
        advice.append("Drink fluids and rest.")
    
    if "headache" in symptoms:
        advice.append("Stay hydrated and reduce screen time.")

    if "vomiting" in symptoms:
        advice.append("Take light meals and stay hydrated.")

    if "chest pain" in symptoms:
        advice.append("Seek medical help immediately.")
        risk_flag = True

    if "breathing" in symptoms:
        advice.append("Monitor breathing carefully.")
        risk_flag = True

    # Medicine side effect logic
    if "itching" in experience:
        advice.append("Possible allergic reaction. Monitor closely.")
    
    if "rash" in experience:
        advice.append("Skin rash may indicate drug reaction.")
    
    if "severe" in experience:
        risk_flag = True

    return advice, risk_flag