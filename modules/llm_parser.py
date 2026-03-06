import ollama
import json

def parse_prescription(text):

    prompt = f"""
You are a medical text parser.

Extract medicine names from the text below.

Return ONLY valid JSON in this format:

{{
 "medicines":[
  {{"name":"Drug 1"}},
  {{"name":"Drug 2"}}
 ]
}}

Text:
{text}

Rules:
- Extract only medicine names
- Do not explain
- Do not write anything except JSON
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role":"user","content":prompt}]
    )

    result = response["message"]["content"]

    try:
        return json.loads(result)
    except:
        return {"medicines":[]}