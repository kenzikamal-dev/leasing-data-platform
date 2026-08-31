"""
Data Quality Schemas using Pandera
Defines the "data contract" for the Silver layer
"""

import pandera as pa
from pandera import Column, Check, DataFrameSchema
from pandera.dtypes import String, Float, Int, DateTime

# ============================================
# Customer Schema
# ============================================
customer_schema = DataFrameSchema(
    {
        "customer_id": Column(String, nullable=False, unique=True),
        "first_name": Column(String, nullable=False),
        "last_name": Column(String, nullable=False),
        "dob": Column(DateTime, nullable=False),
        "ssn_hash": Column(String, nullable=False),
        "address": Column(String, nullable=False),
        "annual_income": Column(Float, nullable=False, checks=Check.greater_than_or_equal_to(0)),
        "employment_status": Column(String, nullable=False),
        "_ingested_at": Column(DateTime, nullable=False),
        "_source_system": Column(String, nullable=False),
    },
    name="customers",
    strict=True,
)

# ============================================
# Lease Schema
# ============================================
lease_schema = DataFrameSchema(
    {
        "lease_id": Column(String, nullable=False, unique=True),
        "customer_id": Column(String, nullable=False),
        "vehicle_vin": Column(String, nullable=False),
        "vehicle_make": Column(String, nullable=False),
        "vehicle_model": Column(String, nullable=False),
        "lease_start": Column(DateTime, nullable=False),
        "lease_end": Column(DateTime, nullable=False),
        "monthly_payment": Column(Float, nullable=False, checks=Check.greater_than(0)),
        "residual_value": Column(Float, nullable=False, checks=Check.greater_than_or_equal_to(0)),
        "status": Column(String, nullable=False),
        "_ingested_at": Column(DateTime, nullable=False),
        "_source_system": Column(String, nullable=False),
    },
    name="leases",
    strict=True,
)

# ============================================
# Credit Score Schema
# ============================================
credit_schema = DataFrameSchema(
    {
        "customer_id": Column(String, nullable=False),
        "score_date": Column(DateTime, nullable=False),
        "credit_score": Column(Int, nullable=False, checks=Check.between(300, 850)),
        "bankruptcy_flag": Column(Int, nullable=False, checks=Check.isin([0, 1])),
        "dti_ratio": Column(Float, nullable=False, checks=Check.between(0, 1)),
        "_ingested_at": Column(DateTime, nullable=False),
        "_source_system": Column(String, nullable=False),
    },
    name="credit_scores",
    strict=True,
)

# ============================================
# Payment Schema
# ============================================
payment_schema = DataFrameSchema(
    {
        "payment_id": Column(String, nullable=False, unique=True),
        "lease_id": Column(String, nullable=False),
        "payment_date": Column(DateTime, nullable=False),
        "amount_due": Column(Float, nullable=False, checks=Check.greater_than(0)),
        "amount_paid": Column(Float, nullable=False, checks=Check.greater_than_or_equal_to(0)),
        "payment_method": Column(String, nullable=False),
        "status": Column(String, nullable=False),
        "_ingested_at": Column(DateTime, nullable=False),
        "_source_system": Column(String, nullable=False),
    },
    name="payments",
    strict=True,
)

# ============================================
# AML Schema
# ============================================
aml_schema = DataFrameSchema(
    {
        "transaction_id": Column(String, nullable=False, unique=True),
        "customer_id": Column(String, nullable=False),
        "transaction_date": Column(DateTime, nullable=False),
        "amount": Column(Float, nullable=False, checks=Check.greater_than(0)),
        "currency": Column(String, nullable=False),
        "counterparty": Column(String, nullable=False),
        "risk_flag": Column(String, nullable=False),
        "_ingested_at": Column(DateTime, nullable=False),
        "_source_system": Column(String, nullable=False),
    },
    name="aml_transactions",
    strict=True,
)

ALL_SCHEMAS = {
    "customers": customer_schema,
    "leases": lease_schema,
    "credit_scores": credit_schema,
    "payments": payment_schema,
    "aml_transactions": aml_schema,
}