from modules.pipeline import prescription_pipeline, symptom_pipeline

def main():

    print("===== MedSafe AI Console Test Mode =====")

    # STEP 1 : Prescription Flow
    
    image_path = r"C:\MedSafe AI\images\prescription.png"

    prescription_result = prescription_pipeline(image_path)

    print("\n===== Prescription Result =====")
    print("Medicines:", prescription_result["medicines"])
    print("Warnings:", prescription_result["warnings"])
    print("Summary:", prescription_result["summary"])

    # STEP 2 : Symptom Flow

    print("\n===== Enter Patient Details =====")

    symptoms = input("Enter symptoms: ")
    age = int(input("Enter age: "))
    gender = input("Enter gender: ")
    experience = input("Describe experience: ")

    symptom_result = symptom_pipeline(
        symptoms,
        age,
        gender,
        prescription_result["medicines"],
        experience
    )

    print("\n===== Symptom Analysis Result =====")
    print("Advice:", symptom_result["advice"])
    print("Risk Percent:", symptom_result["risk_percent"])
    print("Risk Level:", symptom_result["risk_level"])
    print("AI Explanation:", symptom_result["ai_explanation"])

    print("\n===== Process Completed Successfully =====")


if __name__ == "__main__":
    main()