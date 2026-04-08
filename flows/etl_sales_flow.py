import sys
import os
# FIX PATH: agar bisa import etl_pipeline dari folder flows
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from prefect import flow, task
from etl_pipeline import extract, transform, load
from datetime import datetime

@task
def extract_task():
    print("🚀 Extract mulai...")
    return extract()

@task
def transform_task(df):
    print("🔄 Transform mulai...")
    return transform(df)

@task
def load_task(df):
    print("💾 Load mulai...")
    load(df)
    print("✅ Load selesai!")

@flow(name="ETL Sales Mini - Data Engineer Portfolio")
def etl_sales_flow():
    print(f"🎯 ETL Pipeline dimulai - {datetime.now()}")
    df = extract_task()
    df = transform_task(df)
    load_task(df)
    print("🏆 ETL Pipeline SELESAI 100%!")

# Jalankan langsung
if __name__ == "__main__":
    etl_sales_flow()