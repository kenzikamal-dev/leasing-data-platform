"""
Gold Layer: Star Schema Transformation
Builds dimension and fact tables from Silver layer using DuckDB SQL
"""

import duckdb
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent.parent
SILVER_PATH = PROJECT_ROOT / "data" / "silver"
GOLD_PATH = PROJECT_ROOT / "data" / "gold"
GOLD_PATH.mkdir(parents=True, exist_ok=True)

def transform_gold():
    print("\n🥇 === GOLD LAYER TRANSFORMATION ===\n")
    
    # Connect to DuckDB (in-memory)
    conn = duckdb.connect()
    
    # Register Silver tables (read Parquet directly)
    conn.execute(f"""
        CREATE VIEW customers AS 
        SELECT * FROM read_parquet('{SILVER_PATH}/customers.parquet')
    """)
    conn.execute(f"""
        CREATE VIEW leases AS 
        SELECT * FROM read_parquet('{SILVER_PATH}/leases.parquet')
    """)
    conn.execute(f"""
        CREATE VIEW credit_scores AS 
        SELECT * FROM read_parquet('{SILVER_PATH}/credit_scores.parquet')
    """)
    conn.execute(f"""
        CREATE VIEW payments AS 
        SELECT * FROM read_parquet('{SILVER_PATH}/payments.parquet')
    """)
    conn.execute(f"""
        CREATE VIEW aml AS 
        SELECT * FROM read_parquet('{SILVER_PATH}/aml_transactions.parquet')
    """)
    
    # ---- Dimension Tables ----
    print("  📊 Building dim_customer...")
    conn.execute(f"""
        COPY (
            SELECT DISTINCT
                customer_id,
                first_name,
                last_name,
                dob,
                address,
                annual_income,
                employment_status
            FROM customers
        ) TO '{GOLD_PATH}/dim_customer.parquet'
    """)
    print("     ✅ Saved dim_customer.parquet")
    
    print("  📊 Building dim_lease...")
    conn.execute(f"""
        COPY (
            SELECT DISTINCT
                lease_id,
                vehicle_vin,
                vehicle_make,
                vehicle_model,
                lease_start,
                lease_end,
                monthly_payment,
                residual_value,
                status
            FROM leases
        ) TO '{GOLD_PATH}/dim_lease.parquet'
    """)
    print("     ✅ Saved dim_lease.parquet")
    
    # ---- Fact Tables ----
    print("  📊 Building fact_transactions...")
    conn.execute(f"""
        COPY (
            SELECT
                p.payment_id,
                l.lease_id,
                l.customer_id,
                p.payment_date,
                p.amount_due,
                p.amount_paid,
                p.payment_method,
                p.status AS payment_status,
                l.monthly_payment,
                l.vehicle_make,
                l.status AS lease_status
            FROM payments p
            LEFT JOIN leases l ON p.lease_id = l.lease_id
        ) TO '{GOLD_PATH}/fact_transactions.parquet'
    """)
    print("     ✅ Saved fact_transactions.parquet")
    
    print("  📊 Building fact_risk_scores...")
    conn.execute(f"""
        COPY (
            SELECT
                c.customer_id,
                c.score_date,
                c.credit_score,
                c.bankruptcy_flag,
                c.dti_ratio,
                l.lease_id,
                l.monthly_payment,
                l.status AS lease_status
            FROM credit_scores c
            LEFT JOIN leases l ON c.customer_id = l.customer_id
        ) TO '{GOLD_PATH}/fact_risk_scores.parquet'
    """)
    print("     ✅ Saved fact_risk_scores.parquet")
    
    print("  📊 Building fact_aml...")
    conn.execute(f"""
        COPY (
            SELECT
                a.transaction_id,
                a.customer_id,
                a.transaction_date,
                a.amount,
                a.currency,
                a.counterparty,
                a.risk_flag,
                l.lease_id,
                l.monthly_payment,
                l.status AS lease_status
            FROM aml a
            LEFT JOIN leases l ON a.customer_id = l.customer_id
        ) TO '{GOLD_PATH}/fact_aml.parquet'
    """)
    print("     ✅ Saved fact_aml.parquet")
    
    conn.close()
    print("\n✅ Gold layer built successfully!")
    print(f"   📂 Location: {GOLD_PATH}")

if __name__ == "__main__":
    transform_gold()
