"""
Minimal test for Silver layer
"""
import sys
import os
print("1. Python is running...")

try:
    print("2. Attempting to import clean_silver...")
    from src.clean.clean_silver import clean_all
    print("3. Import successful! Running clean_all...")
    clean_all()
    print("4. Done!")
except Exception as e:
    print(f"❌ ERROR: {e}")
    import traceback
    traceback.print_exc()
