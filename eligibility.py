import csv

def find_eligible_schemes(profile):
    eligible = []

    with open("schemes.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if (
                int(row["min_age"]) <= profile["age"] <= int(row["max_age"])
                and profile["income"] <= int(row["max_income"])
                and (row["gender"] == "Any" or row["gender"] == profile["gender"])
                and (row["state"] == "All" or row["state"] == profile["state"])
            ):
                eligible.append(row["scheme_name"])

    return eligible
