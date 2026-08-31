import streamlit as st
import duckdb
from pathlib import Path

st.set_page_config(layout="wide", page_title="Leasing Finance Dashboard")

PROJECT_ROOT = Path(__file__).parent.parent.parent
GOLD_PATH = PROJECT_ROOT / "data" / "gold"

st.title("🏢 Enterprise Leasing Finance Platform")

conn = duckdb.connect()

conn.execute(f"""
    CREATE VIEW dim_lease AS 
    SELECT * FROM read_parquet('{GOLD_PATH}/dim_lease.parquet')
""")
conn.execute(f"""
    CREATE VIEW dim_customer AS 
    SELECT * FROM read_parquet('{GOLD_PATH}/dim_customer.parquet')
""")
conn.execute(f"""
    CREATE VIEW fact_transactions AS 
    SELECT * FROM read_parquet('{GOLD_PATH}/fact_transactions.parquet')
""")
conn.execute(f"""
    CREATE VIEW fact_risk_scores AS 
    SELECT * FROM read_parquet('{GOLD_PATH}/fact_risk_scores.parquet')
""")
conn.execute(f"""
    CREATE VIEW fact_aml AS 
    SELECT * FROM read_parquet('{GOLD_PATH}/fact_aml.parquet')
""")

col1, col2, col3, col4 = st.columns(4)

with col1:
    total_leases = conn.execute("SELECT COUNT(*) FROM dim_lease").fetchone()[0]
    st.metric("📄 Total Leases", total_leases)

with col2:
    active_leases = conn.execute(
        "SELECT COUNT(*) FROM dim_lease WHERE status = 'Active'"
    ).fetchone()[0]
    st.metric("✅ Active Leases", active_leases)

with col3:
    total_revenue = conn.execute(
        "SELECT COALESCE(SUM(amount_paid), 0) FROM fact_transactions"
    ).fetchone()[0]
    st.metric("💰 Total Revenue", f"${total_revenue:,.2f}")

with col4:
    avg_credit = conn.execute(
        "SELECT COALESCE(AVG(credit_score), 0) FROM fact_risk_scores"
    ).fetchone()[0]
    st.metric("📊 Avg Credit Score", f"{avg_credit:.0f}")

st.subheader("📈 Revenue by Vehicle Make")
df_revenue = conn.execute("""
    SELECT 
        vehicle_make,
        SUM(amount_paid) as total_revenue
    FROM fact_transactions
    GROUP BY vehicle_make
    ORDER BY total_revenue DESC
""").df()
st.bar_chart(df_revenue.set_index('vehicle_make'))

st.subheader("📊 Lease Status Breakdown")
df_status = conn.execute("""
    SELECT status, COUNT(*) as count
    FROM dim_lease
    GROUP BY status
""").df()
st.dataframe(df_status)

st.subheader("⚠️ High Risk AML Transactions")
df_aml_high = conn.execute("""
    SELECT 
        customer_id,
        amount,
        currency,
        counterparty,
        risk_flag
    FROM fact_aml
    WHERE risk_flag = 'High'
    LIMIT 10
""").df()
st.dataframe(df_aml_high)

st.subheader("💳 Recent Payments")
df_payments = conn.execute("""
    SELECT 
        payment_id,
        customer_id,
        payment_date,
        amount_paid,
        payment_method,
        payment_status
    FROM fact_transactions
    ORDER BY payment_date DESC
    LIMIT 20
""").df()
st.dataframe(df_payments)

conn.close()
st.success("✅ Dashboard loaded successfully!")
