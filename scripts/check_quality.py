
import csv
from pathlib import Path
from collections import Counter

# 01. Localisation des données

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "data/raw/bank_customers.csv"

# 02. Chargement du CSV

with FILE.open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

# 03. Contrôle de la structure

expected_columns = {
    "customer_id",
    "age",
    "employment_status",
    "monthly_income",
    "monthly_expenses",
    "monthly_loan_payment",
    "outstanding_debt",
    "savings_balance",
    "missed_payments",
    "customer_tenure_years"
}

assert len(rows) == 500, "Nombre de lignes incorrect"
assert set(rows[0]) == expected_columns, "Colonnes incorrectes"

# 04. Contrôle des identifiants

ids = Counter(r["customer_id"] for r in rows)

duplicates = sum(n - 1 for n in ids.values())

# 05. Contrôle des anomalies

seen = set()
valid = 0

for row in rows:

    customer_id = row["customer_id"]

    if customer_id in seen:
        continue

    seen.add(customer_id)

    try:
        is_valid = (
            float(row["monthly_income"]) > 0
            and 18 <= int(row["age"]) <= 100
            and float(row["outstanding_debt"]) >= 0
            and float(row["monthly_loan_payment"]) >= 0
        )

        if is_valid:
            valid += 1

    except (ValueError, TypeError):
        continue

# 06. Calcul des indicateurs qualité

rejected = len(rows) - valid
quality_rate = valid / len(rows) * 100

# 07. Rapport qualité

print("=" * 50)
print("BANKING RISK ANALYTICS - DATA QUALITY")
print("=" * 50)

print("Total lignes :", len(rows))
print("Total colonnes :", len(rows[0]))
print("Clients distincts :", len(ids))
print("Doublons :", duplicates)
print("Lignes valides :", valid)
print("Lignes rejetees :", rejected)
print(f"Taux de qualite : {quality_rate:.2f} %")

# 08. Validation du dataset pédagogique

assert len(ids) == 495
assert duplicates == 5
assert valid == 460
assert rejected == 40

print("=" * 50)
print("DATA QUALITY : SUCCESS")
print("=" * 50)
