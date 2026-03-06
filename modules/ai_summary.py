import ollama

def generate_summary(warnings):

    # If no interactions found
    if not warnings:
        return "No medicine interaction warnings detected. This is an educational safety check only."

    prompt = f"""
You are MedSafe AI, a medicine safety assistant.

Explain these medicine interaction warnings
in simple educational language:

{warnings}

Rules:
- Educational only
- No diagnosis
- Keep answer under 5 lines
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role":"user","content":prompt}]
    )

    return response["message"]["content"]