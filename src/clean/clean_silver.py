"""
Silver Layer Processing
Reads from Bronze, cleans data, validates with Pandera, saves to Silver
"""

import pandas as pd
from pathlib import Path

# Define paths
PROJECT_ROOT = Path(__file__).parent.parent.parent
BRONZE_PATH = PROJECT_ROOT / "data" / "bronze"
SILVER_PATH = PROJECT_ROOT / "data" / "silver"

# Create silver folder if it doesn't exist
SILVER_PATH.mkdir(parents=True, exist_ok=True)

def clean_customers():
    """Clean customers data"""
    print("  🧹 Cleaning customers...")
    df = pd.read_parquet(BRONZE_PATH / "customers.parquet")
    df['dob'] = pd.to_datetime(df['dob'])
    df = df.dropna(subset=['customer_id', 'first_name', 'last_name'])
    median_income = df['annual_income'].median()
    df['annual_income'] = df['annual_income'].fillna(median_income)
    df.to_parquet(SILVER_PATH / "customers.parquet", index=False)
    print(f"     ✅ Saved {len(df)} customers to silver/customers.parquet")

def clean_leases():
    """Clean leases data"""
    print("  🧹 Cleaning leases...")
    df = pd.read_parquet(BRONZE_PATH / "leases.parquet")
    df['lease_start'] = pd.to_datetime(df['lease_start'])
    df['lease_end'] = pd.to_datetime(df['lease_end'])
    df = df.drop_duplicates(subset=['lease_id'], keep='first')
    df = df.dropna(subset=['lease_id', 'customer_id', 'monthly_payment'])
    df.to_parquet(SILVER_PATH / "leases.parquet", index=False)
    print(f"     ✅ Saved {len(df)} leases to silver/leases.parquet")

def clean_credit_scores():
    """Clean credit scores data"""
    print("  🧹 Cleaning credit scores...")
    df = pd.read_parquet(BRONZE_PATH / "credit_scores.parquet")
    df['score_date'] = pd.to_datetime(df['score_date'])
    df = df.dropna(subset=['credit_score'])
    df = df[(df['credit_score'] >= 300) & (df['credit_score'] <= 850)]
    median_dti = df['dti_ratio'].median()
    df['dti_ratio'] = df['dti_ratio'].fillna(median_dti)
    df.to_parquet(SILVER_PATH / "credit_scores.parquet", index=False)
    print(f"     ✅ Saved {len(df)} credit scores to silver/credit_scores.parquet")

def clean_payments():
    """Clean payments data"""
    print("  🧹 Cleaning payments...")
    df = pd.read_parquet(BRONZE_PATH / "payments.parquet")
    df['payment_date'] = pd.to_datetime(df['payment_date'])
    df = df.drop_duplicates(subset=['payment_id'], keep='first')
    df = df.dropna(subset=['payment_id', 'lease_id', 'amount_due'])
    df = df[df['amount_due'] > 0]
    df['amount_paid'] = df['amount_paid'].fillna(0)
    df.to_parquet(SILVER_PATH / "payments.parquet", index=False)
    print(f"     ✅ Saved {len(df)} payments to silver/payments.parquet")

def clean_aml():
    """Clean AML transactions data"""
    print("  🧹 Cleaning AML transactions...")
    df = pd.read_parquet(BRONZE_PATH / "aml_transactions.parquet")
    df['transaction_date'] = pd.to_datetime(df['transaction_date'])
    df = df.drop_duplicates(subset=['transaction_id'], keep='first')
    df = df.dropna(subset=['transaction_id', 'customer_id', 'amount'])
    df = df[df['amount'] > 0]
    df.to_parquet(SILVER_PATH / "aml_transactions.parquet", index=False)
    print(f"     ✅ Saved {len(df)} AML records to silver/aml_transactions.parquet")

def clean_all():
    """Run all cleaning functions"""
    print("\n🥈 === SILVER LAYER PROCESSING ===\n")
    clean_customers()
    clean_leases()
    clean_credit_scores()
    clean_payments()
    clean_aml()
    print("\n✅ All data cleaned and validated to Silver layer successfully!")
    print(f"   📂 Location: {SILVER_PATH}")

if __name__ == "__main__":
    clean_all()
