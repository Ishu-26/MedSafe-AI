import json

with open("database/db_drug_interactions.json") as f:
    interactions = json.load(f)


def check_interactions(medicine_list):

    warnings = []

    for i in range(len(medicine_list)):
        for j in range(i+1,len(medicine_list)):

            m1 = medicine_list[i]
            m2 = medicine_list[j]

            for item in interactions:

                if (item["Drug 1"] == m1 and item["Drug 2"] == m2) or \
                   (item["Drug 1"] == m2 and item["Drug 2"] == m1):

                    warnings.append(item["Interaction Description"])

    return warnings