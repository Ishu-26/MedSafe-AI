from modules.symptom_analyzer import analyze_symptoms
from modules.symptom_ai import generate_symptom_explanation
from modules.side_effect_monitor import analyze_side_effect
from modules.risk_predictor import calculate_risk


def full_health_analysis(symptoms, age, gender, medicines, experience):

    advice, risk_flag = analyze_symptoms(symptoms)

    side_effect_score = analyze_side_effect(
        age,
        gender,
        medicines,
        experience
    )

    risk_percent, level = calculate_risk(
        symptoms,
        side_effect_score
    )

    ai_text = generate_symptom_explanation(
        symptoms,
        advice
    )

    return {

        "advice": advice,
        "risk_percent": risk_percent,
        "risk_level": level,
        "ai_explanation": ai_text
    }