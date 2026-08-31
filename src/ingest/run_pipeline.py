cat > run_pipeline.py << 'EOF'
"""
Main Pipeline Orchestrator
Runs the complete data pipeline: Bronze → Silver → Gold
Usage: python run_pipeline.py --date 2026-08-30
"""

import logging
import argparse
from src.ingest.ingest_bronze import ingest_all

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def run_full_pipeline(date_str: str):
    """Execute the complete ETL pipeline"""
    logging.info(f"🚀 Starting pipeline for date: {date_str}")
    
    # ============================================
    # STEP 1: Bronze Layer (Ingestion)
    # ============================================
    logging.info("📥 Step 1: Ingesting raw data to Bronze layer...")
    try:
        ingest_all()
    except Exception as e:
        logging.error(f"❌ Bronze ingestion failed: {e}")
        raise
    
    # ============================================
    # STEP 2: Silver Layer (Cleaning & Validation)
    # ============================================
    logging.info("🧹 Step 2: Cleaning and validating data (Silver layer)...")
    # TODO: We will add this in Step 5
    
    # ============================================
    # STEP 3: Gold Layer (Transform to Star Schema)
    # ============================================
    logging.info("🔄 Step 3: Transforming to Gold layer...")
    # TODO: We will add this in Step 6
    
    logging.info("✅ Pipeline completed successfully!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run the Leasing Data Pipeline")
    parser.add_argument(
        "--date", 
        help="Run date (YYYY-MM-DD)", 
        default="2026-08-30"
    )
    args = parser.parse_args()
    run_full_pipeline(args.date)
EOF