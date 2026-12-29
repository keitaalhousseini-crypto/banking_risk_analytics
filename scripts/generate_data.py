
import csv
import random
from pathlib import Path

# Reproductibilité
random.seed(42)

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data" / "raw" / "bank_customers.csv"

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

COLUMNS = [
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
]

# Profils financiers synthétiques
profiles = [
    "comfortable"
] * 200 + [
    "intermediate"
] * 150 + [
    "fragile"
] * 100 + [
    "very_fragile"
] * 50

random.shuffle(profiles)

# Paramètres :
# revenu min/max, ratio dépenses min/max,
# ratio crédit min/max, incidents max
settings = {
    "comfortable": (
        6000, 14000, 0.30, 0.50, 0.05, 0.25, 0
    ),
    "intermediate": (
        4000, 9000, 0.40, 0.60, 0.20, 0.35, 1
    ),
    "fragile": (
        2800, 6500, 0.45, 0.65, 0.30, 0.50, 3
    ),
    "very_fragile": (
        1800, 4500, 0.55, 0.80, 0.40, 0.70, 6
    )
}

rows = []

for i, profile in enumerate(profiles, start=1):

    (
        income_min,
        income_max,
        expense_min,
        expense_max,
        loan_min,
        loan_max,
        max_missed
    ) = settings[profile]

    age = random.randint(18, 85)

    if age >= 65:
        employment = "Retired"
    else:
        employment = random.choices(
            [
                "Employed",
                "Self-employed",
                "Unemployed",
                "Temporary"
            ],
            weights=[65, 15, 8, 12],
            k=1
        )[0]

    income = round(
        random.uniform(income_min, income_max), 2
    )

    expenses = round(
        income * random.uniform(
            expense_min, expense_max
        ), 2
    )

    loan_payment = round(
        income * random.uniform(
            loan_min, loan_max
        ), 2
    )

    debt = round(
        loan_payment * random.randint(12, 120), 2
    )

    savings = round(
        income * random.uniform(0, 12), 2
    )

    rows.append({
        "customer_id": f"CUST{i:04d}",
        "age": age,
        "employment_status": employment,
        "monthly_income": income,
        "monthly_expenses": expenses,
        "monthly_loan_payment": loan_payment,
        "outstanding_debt": debt,
        "savings_balance": savings,
        "missed_payments": random.randint(
            0, max_missed
        ),
        "customer_tenure_years": random.randint(
            0, min(30, age - 18)
        )
    })

# Injection de 40 anomalies sur 40 lignes distinctes.
# Les lignes 0 à 459 restent conformes.

for i in range(460, 470):
    rows[i]["monthly_income"] = ""

for i in range(470, 475):
    rows[i]["monthly_income"] = -2500

for i in range(475, 480):
    rows[i]["monthly_income"] = 0

for i in range(480, 485):
    rows[i]["outstanding_debt"] = -10000

for i in range(485, 490):
    rows[i]["age"] = random.choice([12, 150])

for i in range(490, 495):
    rows[i]["monthly_loan_payment"] = -500

# Cinq doublons exacts
for i in range(495, 500):
    rows[i] = rows[i - 495].copy()

# Mélanger les lignes pour rendre l'audit réaliste
random.shuffle(rows)

# Export CSV
with OUTPUT.open(
    "w", newline="", encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file, fieldnames=COLUMNS
    )

    writer.writeheader()
    writer.writerows(rows)

print("=" * 50)
print("BANKING RISK ANALYTICS")
print("=" * 50)
print(f"Fichier : {OUTPUT}")
print(f"Nombre de lignes : {len(rows)}")
print(f"Nombre de colonnes : {len(COLUMNS)}")
print("Anomalies injectées : 40")
print("Lignes conformes attendues : 460")
print("Taux de qualité attendu : 92 %")
print("GENERATION : SUCCESS")
