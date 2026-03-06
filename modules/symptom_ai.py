import ollama

def generate_symptom_explanation(symptoms, advice,experience):

    prompt = f"""
User symptoms:

{symptoms}

Medicine experience: 

{experience}

Basic Advice:

{advice}

Explain in simple educational language.

Include:
- Possible causes
- Home remedies
- Lifestyle tips
- Warning signs

Do NOT give diagnosis.
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role":"user","content":prompt}]
    )

    return response["message"]["content"]