"""
Master Pipeline Orchestrator
Runs Bronze → Silver → Gold in sequence
Usage: python run_pipeline.py --date 2026-08-30
"""

import logging
import argparse
from src.ingest.ingest_bronze import ingest_all
from src.clean.clean_silver import clean_all
from src.transform.transform_gold import transform_gold

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def run_full_pipeline(date_str: str):
    logging.info(f"🚀 Starting pipeline for date: {date_str}")
    
    # Step 1: Bronze
    logging.info("📥 Step 1: Ingesting raw data to Bronze...")
    ingest_all()
    
    # Step 2: Silver
    logging.info("🧹 Step 2: Cleaning and validating (Silver)...")
    clean_all()
    
    # Step 3: Gold
    logging.info("🔄 Step 3: Transforming to Gold (Star Schema)...")
    transform_gold()
    
    logging.info("✅ Pipeline completed successfully!")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", default="2026-08-30")
    args = parser.parse_args()
    run_full_pipeline(args.date)
