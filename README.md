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
```bash
etl-sales-mini/
├── flows/
│   └── etl_sales_flow.py
├── logs/
│   └── etl.log
├── sample_data/
│   └── sales_data.csv
├── config.py
├── etl_pipeline.py
├── .env
├── requirements.txt
└── README.md
```

## 🚀 Cara Menjalankan

### 1. Install Dependencies
```bash
cd etl-sales-mini
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Setup Database PostgreSQL
```bash
SQLCREATE DATABASE de_mini;
```

### 3. Konfigurasi Environment
Pastikan file .env sudah diisi dengan kredensial PostgreSQL Anda.
```bash
# PostgreSQL credential
DB_HOST=localhost
DB_PORT=5432
DB_NAME=username
DB_USER=dbname
DB_PASSWORD=password
```

### 4. Jalankan ETL
```bash
python flows/etl_sales_flow.py
```

### 5. Buka Prefect Dashboard
```bash
prefect server start
```
Buka: http://127.0.0.1:4200

## 📊 Architecture
```mermaid
graph TD
    A[CSV Source<br/>sales_data.csv] --> B[Extract Layer<br/>Auto rename kolom]
    B --> C[Transform +<br/>Data Quality Checks]
    C --> D[Load Layer]
    D --> E[(PostgreSQL<br/>Star Schema)]
    E --> F[fact_sales]
    E --> G[dim_date]
    H[Prefect Orchestration] -.-> B
    H -.-> C
    H -.-> D
```

Made with ❤️ by Prema ADK
Data Engineer Portfolio | Indonesia, April 2026