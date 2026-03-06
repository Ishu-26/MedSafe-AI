import json
from rapidfuzz import process

# Load medicine database
with open("database/medicine_matcher.json") as f:
    medicines = json.load(f)

medicine_names = [m["drug_name"] for m in medicines]


def find_medicine(word):

    match = process.extractOne(word, medicine_names)

    if match and match[1] > 80:
        return match[0]

    return None


def extract_medicines_from_text(text):

    found = []

    words = text.split()

    for word in words:

        med = find_medicine(word)

        if med:
            found.append(med)

    return list(set(found))