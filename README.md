cat > README.md << 'EOF'
# ETL Sales Mini Pipeline
**Data Engineer Portfolio Project**

End-to-End ETL Pipeline production-ready dalam 1 malam.

---

## ✨ Features
- Extract data dari CSV (auto rename kolom)
- Transform + Business Logic
- Data Quality Check (null, negative value, duplicate)
- Load ke PostgreSQL dengan **Star Schema** (fact + dim)
- Orchestration menggunakan **Prefect**
- Logging lengkap + Error Handling
- Idempotent pipeline

## 🛠 Tech Stack
| Layer            | Technology              |
|------------------|-------------------------|
| Language         | Python 3.14             |
| Data Processing  | Pandas                  |
| Database         | PostgreSQL              |
| Orchestration    | Prefect                 |
| Schema           | Star Schema             |

## 📁 Project Structure
etl-sales-mini/
├── flows/
│   └── etl_sales_flow.py          # Prefect Flow
├── logs/
│   └── etl.log
├── sample_data/
│   └── sales_data.csv
├── config.py
├── etl_pipeline.py                # Core ETL
├── .env
├── requirements.txt
└── README.md
text## 🚀 Cara Menjalankan

### 1. Install Dependencies
```bash
cd etl-sales-mini
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Setup Database
```bash
SQLCREATE DATABASE de_mini;
```

### 3. Jalankan ETL
```bash
python flows/etl_sales_flow.py
```

### 4. Buka Prefect Dashboard
```bash
prefect server start
```
Buka: http://127.0.0.1:4200

## 📊 Architecture
textCSV (sales_data) 
    ↓ Extract
    ↓ Transform + Data Quality Check
    ↓ Load → fact_sales + dim_date
    ↓ Orchestrated by Prefect

Made with ❤️ by Prema ADK
Data Engineer Portfolio | Indonesia, April 2026
EOF

echo "✅ README.md sudah diperbaiki dan rapi!"