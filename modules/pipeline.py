from modules.ocr_module import extract_text
from modules.llm_parser import parse_prescription
from modules.validator import validate_medicines
from modules.interaction_checker import check_interactions
from modules.ai_summary import generate_summary

from modules.database import save_prescription, save_interactions
from modules.utils import log_event


from modules.symptom_analyzer import analyze_symptoms
from modules.side_effect_monitor import analyze_side_effect
from modules.risk_predictor import calculate_risk
from modules.symptom_ai import generate_symptom_explanation
from modules.database import save_side_effect



def prescription_pipeline(image_path):

    # STEP 1 - OCR
    text = extract_text(image_path)
    log_event("OCR completed")

    # STEP 2 - LLM Parsing
    parsed = parse_prescription(text)
    log_event("LLM parsing completed")

    # STEP 3 - Medicine Validation
    medicines = validate_medicines(parsed)
    log_event("Medicine validation completed")

    # Save prescription
    save_prescription(text, medicines)
    log_event("Prescription saved")

    # STEP 4 - Interaction Check
    warnings = check_interactions(medicines)
    log_event("Interaction checking completed")

    # Save interactions
    save_interactions(medicines, warnings)
    log_event("Interactions saved")

    # STEP 5 - AI Summary
    summary = generate_summary(warnings)
    log_event("AI summary generated")

    return {
        "ocr_text": text,
        "medicines": medicines,
        "warnings": warnings,
        "summary": summary
    }





def symptom_pipeline(symptoms, age, gender, medicines, experience):

    # STEP 1 - Basic Symptom Analysis
    advice, emergency_flag = analyze_symptoms(symptoms, experience)
    log_event("Symptom analysis completed")

    # STEP 2 - Side Effect Monitoring
    side_effect_score = analyze_side_effect(
        age,
        gender,
        medicines,
        experience
    )
    log_event("Side effect analysis completed")

    # STEP 3 - Risk Prediction
    risk_percent, level = calculate_risk(
        symptoms,
        side_effect_score
    )
    log_event("Risk prediction completed")

    # Save to database
    save_side_effect(
        age,
        gender,
        medicines,
        symptoms,
        experience,
        risk_percent,
        level
    )
    log_event("Side effects saved")

    # STEP 4 - AI Explanation
   
    explanation = generate_symptom_explanation(
    symptoms,
    experience,
    advice
)
    log_event("Symptom AI explanation generated")

    return {
        "advice": advice,
        "risk_percent": risk_percent,
        "risk_level": level,
        "ai_explanation": explanation
    }