import pandas as pd
import numpy as np
import json
from faker import Faker
from datetime import datetime, timedelta
import random
import os

# Seed for reproducibility
fake = Faker()
Faker.seed(42)
random.seed(42)
np.random.seed(42)

# Create raw data folder
os.makedirs("data/raw", exist_ok=True)

# --- Configuration ---
num_customers = 200
num_leases = 500
num_payments = 3000
num_credit_records = 500
num_aml_records = 100

print("🔄 Generating fake data...")

# ============================================================================
# 1. Generate Customers (CRM)
# ============================================================================
print("  📋 Generating customers...")
customer_ids = [f"C-{i:04d}" for i in range(1, num_customers + 1)]
customers = []
for cid in customer_ids:
    customers.append({
        "customer_id": cid,
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "dob": fake.date_of_birth(minimum_age=21, maximum_age=75).isoformat(),
        "ssn_hash": fake.sha256(),
        "address": fake.street_address() + ", " + fake.city(),
        "annual_income": random.randint(30000, 200000),
        "employment_status": random.choices(
            ["Employed", "Self-Employed", "Retired", "Unemployed"],
            weights=[0.6, 0.2, 0.1, 0.1]
        )[0]
    })
df_customers = pd.DataFrame(customers)
df_customers.to_json("data/raw/customers.json", orient="records", indent=2)

# ============================================================================
# 2. Generate Leases (Leasing Operations)
# ============================================================================
print("  📋 Generating leases...")
lease_ids = [f"L-{i:04d}" for i in range(1, num_leases + 1)]
leases = []
vehicle_makes = ["Toyota", "Ford", "Honda", "Chevrolet", "BMW", "Mercedes", "Tesla", "Nissan"]

# FIXED: 5 statuses and 5 matching weights
statuses = ["Active", "Active", "Active", "Ended", "Defaulted"]
status_weights = [0.5, 0.3, 0.15, 0.04, 0.01]  # 5 items = 5 weights

for lid in lease_ids:
    start_date = fake.date_between(start_date="-3y", end_date="today")
    end_date = start_date + timedelta(days=random.randint(730, 1095))
    leases.append({
        "lease_id": lid,
        "customer_id": random.choice(customer_ids),
        "vehicle_vin": fake.vin(),
        "vehicle_make": random.choice(vehicle_makes),
        "vehicle_model": fake.word().capitalize() + "X",
        "lease_start": start_date.isoformat(),
        "lease_end": end_date.isoformat(),
        "monthly_payment": round(random.uniform(200, 1200), 2),
        "residual_value": round(random.uniform(5000, 30000), 2),
        "status": random.choices(statuses, weights=status_weights)[0]
    })
df_leases = pd.DataFrame(leases)
df_leases.to_csv("data/raw/leases.csv", index=False)

# ============================================================================
# 3. Generate Credit Scores (Credit Risk) - FIXED!
# ============================================================================
print("  📋 Generating credit scores...")
credit_scores = []
for _ in range(num_credit_records):
    # Just pick a random customer each time (allows duplicates, which is realistic)
    cid = random.choice(customer_ids)
    date_offset = random.randint(0, 365)
    score_date = (datetime.now() - timedelta(days=date_offset)).isoformat()
    credit_scores.append({
        "customer_id": cid,
        "score_date": score_date,
        "credit_score": random.randint(580, 820),
        "bankruptcy_flag": random.choices([True, False], weights=[0.05, 0.95])[0],
        "dti_ratio": round(random.uniform(0.1, 0.6), 2)
    })
df_credit = pd.DataFrame(credit_scores)
df_credit.to_json("data/raw/credit_scores.json", orient="records", indent=2)

# ============================================================================
# 4. Generate Payments (Funding)
# ============================================================================
print("  📋 Generating payments...")
payment_ids = [f"P-{i:04d}" for i in range(1, num_payments + 1)]
payments = []
methods = ["ACH", "Wire", "Credit Card", "Cash"]
statuses_pay = ["Paid", "Partial", "Failed"]
status_weights_pay = [0.8, 0.1, 0.1]  # 3 items = 3 weights

for pid in payment_ids:
    selected_lease = random.choice(lease_ids)
    lease_start = df_leases[df_leases['lease_id'] == selected_lease]['lease_start'].iloc[0]
    start_dt = datetime.fromisoformat(lease_start)
    pay_date = fake.date_between(start_date=start_dt, end_date="today")
    due = df_leases[df_leases['lease_id'] == selected_lease]['monthly_payment'].iloc[0]
    paid = due if random.random() > 0.1 else round(due * random.uniform(0.5, 0.9), 2)
    payments.append({
        "payment_id": pid,
        "lease_id": selected_lease,
        "payment_date": pay_date.isoformat(),
        "amount_due": due,
        "amount_paid": paid,
        "payment_method": random.choice(methods),
        "status": random.choices(statuses_pay, weights=status_weights_pay)[0]
    })
df_payments = pd.DataFrame(payments)
df_payments.to_csv("data/raw/payments.csv", index=False)

# ============================================================================
# 5. Generate AML Transactions (AML/KYC)
# ============================================================================
print("  📋 Generating AML transactions...")
aml_ids = [f"T-{i:04d}" for i in range(1, num_aml_records + 1)]
aml = []
currencies = ["USD", "EUR", "GBP"]
currency_weights = [0.7, 0.2, 0.1]
risk_flags = ["Low", "Medium", "High"]
risk_weights = [0.3, 0.5, 0.2]

for tid in aml_ids:
    aml.append({
        "transaction_id": tid,
        "customer_id": random.choice(customer_ids),
        "transaction_date": fake.date_between(start_date="-1y", end_date="today").isoformat(),
        "amount": round(random.uniform(5000, 100000), 2),
        "currency": random.choices(currencies, weights=currency_weights)[0],
        "counterparty": fake.company(),
        "risk_flag": random.choices(risk_flags, weights=risk_weights)[0]
    })
df_aml = pd.DataFrame(aml)
df_aml.to_csv("data/raw/aml_transactions.csv", index=False)

# ============================================================================
# Summary
# ============================================================================
print("\n✅ SUCCESS! All 5 datasets generated in 'data/raw/'")
print(f"   - customers.json ({len(df_customers)} records)")
print(f"   - leases.csv ({len(df_leases)} records)")
print(f"   - credit_scores.json ({len(df_credit)} records)")
print(f"   - payments.csv ({len(df_payments)} records)")
print(f"   - aml_transactions.csv ({len(df_aml)} records)")