import os
from dotenv import load_dotenv

load_dotenv()

# Database config (ubah sesuai PostgreSQL kamu)
DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "database": "de_mini",
    "user": "adkverse",           # ganti dengan user kamu
    "password": "ServBay.dev"     # ganti dengan password kamu
}

# Path
CSV_PATH = "sample_data/sales_data.csv"
LOG_PATH = "logs/etl.log"