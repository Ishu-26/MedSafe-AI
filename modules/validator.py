import json
from rapidfuzz import process, fuzz

# Load medicine database
with open("database/medicine_matcher.json") as f:
    db = json.load(f)

medicine_names = [m["drug_name"].lower() for m in db]


# Remove dosage words and garbage
def clean_name(name):

    remove_words = [
        "bid","tid","qd","od","bd",
        "mg","ml","tab","tablet",
        "capsule","rx"
    ]

    name = name.lower()

    for w in remove_words:
        name = name.replace(w," ")

    return " ".join(name.split())


def validate_medicines(medicine_json):

    valid = []

    for med in medicine_json["medicines"]:

        raw_name = med["name"]

        name = clean_name(raw_name)

        # Try multiple fuzzy methods
        match1 = process.extractOne(
            name,
            medicine_names,
            scorer=fuzz.partial_ratio
        )

        match2 = process.extractOne(
            name,
            medicine_names,
            scorer=fuzz.token_sort_ratio
        )

        # Choose best match
        best_match = match1 if match1[1] > match2[1] else match2

        print(raw_name,"→",best_match)

        if best_match:

            drug = best_match[0]
            score = best_match[1]

           
            if score > 70:

               
                if len(drug) < 6:
                    continue

                valid.append(drug.capitalize())

    return list(set(valid))