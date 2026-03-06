def analyze_side_effect(age, gender, medicines, experience):

    risk = 0

    if age > 60:
        risk += 20

    if "dizziness" in experience.lower():
        risk += 20

    if "vomiting" in experience.lower():
        risk += 15

    if len(medicines) > 3:
        risk += 20

    return risk