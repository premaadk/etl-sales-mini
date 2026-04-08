import pandas as pd
import logging
from sqlalchemy import create_engine, text
from datetime import datetime
import os
from config import DB_CONFIG, CSV_PATH, LOG_PATH

# Setup logging
logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def extract():
    logging.info("🚀 START EXTRACT")
    
    if not os.path.exists(CSV_PATH):
        logging.warning("CSV tidak ada, download sample data...")
        url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
        df = pd.read_csv(url)
        logging.info(f"✅ Sample data di-download: {CSV_PATH}")
    else:
        df = pd.read_csv(CSV_PATH)
        logging.info(f"✅ Menggunakan CSV yang sudah ada: {CSV_PATH}")
    
    # === FIX: Rename kolom ===
    rename_dict = {
        'total_bill': 'price',
        'tip': 'quantity',
        'day': 'order_date'
    }
    df = df.rename(columns=rename_dict)
    
    # === FIX BARU: Map nama hari ke tanggal asli (supaya bisa jadi datetime) ===
    day_map = {
        'Sun': '2026-04-05',
        'Sat': '2026-04-04',
        'Thur': '2026-04-02',
        'Fri': '2026-04-03'
    }
    df['order_date'] = df['order_date'].map(day_map)
    
    # Pastikan quantity integer
    if 'quantity' in df.columns:
        df['quantity'] = df['quantity'].astype(int)
    
    # Simpan ulang CSV dengan kolom yang sudah benar
    os.makedirs(os.path.dirname(CSV_PATH), exist_ok=True)
    df.to_csv(CSV_PATH, index=False)
    
    logging.info(f"Extract selesai: {len(df)} baris | Kolom: {list(df.columns)}")
    return df

def run_data_quality_check(df):
    logging.info("🔍 RUNNING DATA QUALITY CHECK...")
    checks = {
        "total_rows": len(df),
        "null_values": df.isnull().sum().to_dict(),
        "duplicate_rows": df.duplicated().sum(),
        "negative_price": (df['price'] < 0).sum() if 'price' in df.columns else 0,
        "negative_quantity": (df['quantity'] < 0).sum() if 'quantity' in df.columns else 0,
    }
    logging.info(f"✅ Data Quality: {checks}")
    
    if checks["negative_price"] > 0 or checks["negative_quantity"] > 0:
        logging.error("❌ Data Quality FAILED!")
        raise ValueError("Data quality check gagal!")
    
    logging.info("✅ Data Quality PASSED!")
    return checks

def transform(df):
    logging.info("🔄 START TRANSFORM")
    df = df.dropna()
    df['total_price'] = df['price'] * df['quantity']
    df['order_date'] = pd.to_datetime(df['order_date'])   # sekarang aman
    df['etl_timestamp'] = datetime.now()
    df['category'] = 'Food & Beverage'
    
    run_data_quality_check(df)
    
    logging.info(f"Transform selesai: {len(df)} baris")
    return df

def load(df):
    logging.info("💾 START LOAD")
    
    engine = create_engine(
        f"postgresql+psycopg2://{DB_CONFIG['user']}:{DB_CONFIG['password']}@"
        f"{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"
    )
    
    create_fact_table_sql = """
    CREATE TABLE IF NOT EXISTS fact_sales (
        price           FLOAT,
        quantity        INTEGER,
        order_date      DATE,
        total_price     FLOAT,
        etl_timestamp   TIMESTAMP,
        category        VARCHAR(50)
    );
    """
    with engine.connect() as conn:
        conn.execute(text(create_fact_table_sql))
    
    df.to_sql('fact_sales', engine, if_exists='append', index=False, method='multi')
    logging.info("✅ LOAD BERHASIL ke PostgreSQL table: fact_sales")

    # Dimension Table
    logging.info("📊 MEMBUAT DIMENSION TABLE dim_date...")
    dim_date = df[['order_date']].drop_duplicates()
    dim_date['date_key'] = dim_date['order_date'].dt.strftime('%Y%m%d')
    dim_date.to_sql('dim_date', engine, if_exists='replace', index=False)
    logging.info("✅ Dimension table 'dim_date' berhasil dibuat")
    
    return True

if __name__ == "__main__":
    try:
        logging.info("="*60)
        logging.info("🎯 ETL PIPELINE MINI SALES - DATA ENGINEER PROJECT DIMULAI")
        
        df = extract()
        df = transform(df)
        load(df)
        
        logging.info("🏆 ETL SELESAI 100% BERHASIL!")
        print("\n✅ ETL Pipeline BERHASIL dijalankan!")
        print("📁 Cek log lengkap di: logs/etl.log")
        print("🗄️  Tabel yang dibuat: fact_sales + dim_date")
        
    except Exception as e:
        logging.error(f"❌ ERROR: {str(e)}", exc_info=True)
        print(f"\n❌ Error: {e}")