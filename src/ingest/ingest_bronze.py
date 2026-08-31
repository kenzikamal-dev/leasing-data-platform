"""
Bronze Layer Ingestion
Reads raw data from data/raw/ and saves as Parquet in data/bronze/
Adds metadata columns: _ingested_at, _source_system
"""

import pandas as pd
import os
from datetime import datetime
from pathlib import Path

# Define paths
PROJECT_ROOT = Path(__file__).parent.parent.parent
RAW_PATH = PROJECT_ROOT / "data" / "raw"
BRONZE_PATH = PROJECT_ROOT / "data" / "bronze"

# Create bronze folder if it doesn't exist
BRONZE_PATH.mkdir(parents=True, exist_ok=True)

# Current timestamp for metadata
NOW = datetime.now().isoformat()

def ingest_customers():
    """Ingest customers.json -> bronze/customers.parquet"""
    print("  📥 Ingesting customers...")
    df = pd.read_json(RAW_PATH / "customers.json")
    
    # Add metadata columns
    df['_ingested_at'] = NOW
    df['_source_system'] = 'crm'
    
    # Save as Parquet
    df.to_parquet(BRONZE_PATH / "customers.parquet", index=False)
    print(f"     ✅ Saved {len(df)} customers to bronze/customers.parquet")

def ingest_leases():
    """Ingest leases.csv -> bronze/leases.parquet"""
    print("  📥 Ingesting leases...")
    df = pd.read_csv(RAW_PATH / "leases.csv")
    
    df['_ingested_at'] = NOW
    df['_source_system'] = 'leasing_ops'
    
    df.to_parquet(BRONZE_PATH / "leases.parquet", index=False)
    print(f"     ✅ Saved {len(df)} leases to bronze/leases.parquet")

def ingest_credit_scores():
    """Ingest credit_scores.json -> bronze/credit_scores.parquet"""
    print("  📥 Ingesting credit scores...")
    df = pd.read_json(RAW_PATH / "credit_scores.json")
    
    df['_ingested_at'] = NOW
    df['_source_system'] = 'credit_agency'
    
    df.to_parquet(BRONZE_PATH / "credit_scores.parquet", index=False)
    print(f"     ✅ Saved {len(df)} credit scores to bronze/credit_scores.parquet")

def ingest_payments():
    """Ingest payments.csv -> bronze/payments.parquet"""
    print("  📥 Ingesting payments...")
    df = pd.read_csv(RAW_PATH / "payments.csv")
    
    df['_ingested_at'] = NOW
    df['_source_system'] = 'bank_funding'
    
    df.to_parquet(BRONZE_PATH / "payments.parquet", index=False)
    print(f"     ✅ Saved {len(df)} payments to bronze/payments.parquet")

def ingest_aml():
    """Ingest aml_transactions.csv -> bronze/aml_transactions.parquet"""
    print("  📥 Ingesting AML transactions...")
    df = pd.read_csv(RAW_PATH / "aml_transactions.csv")
    
    df['_ingested_at'] = NOW
    df['_source_system'] = 'aml_compliance'
    
    df.to_parquet(BRONZE_PATH / "aml_transactions.parquet", index=False)
    print(f"     ✅ Saved {len(df)} AML records to bronze/aml_transactions.parquet")

def ingest_all():
    """Run all ingestion functions"""
    print("\n🥉 === BRONZE LAYER INGESTION ===\n")
    ingest_customers()
    ingest_leases()
    ingest_credit_scores()
    ingest_payments()
    ingest_aml()
    print("\n✅ All data ingested to Bronze layer successfully!")
    print(f"   📂 Location: {BRONZE_PATH}")

if __name__ == "__main__":
    ingest_all()