import csv

input_file = "data/telco_churn.csv"
output_file = "data/telco_churn_clean.csv"

seen_ids = set()
cleaned_rows = []
fixed_blanks = 0

with open(input_file, mode="r", encoding="utf-8-sig", newline="") as infile:
    reader = csv.DictReader(infile)
    fieldnames = reader.fieldnames + ["TenureGroup"]

    for row in reader:
        # 1. Skip duplicate customerIDs if any
        cid = row["customerID"].strip()
        if cid in seen_ids:
            continue
        seen_ids.add(cid)

        # 2. Fix blank TotalCharges (happens when tenure == 0)
        tenure = int(row["tenure"])
        total_charges = row["TotalCharges"].strip()
        if total_charges == "":
            row["TotalCharges"] = "0.0"
            fixed_blanks += 1

        # 3. Create TenureGroup column for SQL & Power BI
        if tenure <= 12:
            row["TenureGroup"] = "0-1 Year"
        elif tenure <= 24:
            row["TenureGroup"] = "1-2 Years"
        elif tenure <= 48:
            row["TenureGroup"] = "2-4 Years"
        else:
            row["TenureGroup"] = "4+ Years"

        cleaned_rows.append(row)

with open(output_file, mode="w", encoding="utf-8", newline="") as outfile:
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(cleaned_rows)

print(f"Done! Saved {len(cleaned_rows)} clean rows to {output_file}")
print(f"Fixed {fixed_blanks} blank TotalCharges values.")