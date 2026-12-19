import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

DB_HOST= os.getenv("DB_HOST")
DB_PORT=int(os.getenv("DB_PORT","3306"))
DB_USER=os.getenv("DB_USER")
DB_PASSWORD=os.getenv("DB_PASSWORD")
DB_NAME=os.getenv("DB_NAME")

BASE_DIR=Path(__file__).resolve().parent.parent

DATA_DIR=BASE_DIR/"data"
OUTPUT_DIR=BASE_DIR/"output"
CLEANED_DIR=OUTPUT_DIR/"cleaned"
REJECTED_DIR=OUTPUT_DIR/"rejected"
REPORTS_DIR=OUTPUT_DIR/"reports"
LOG_DIR=BASE_DIR/"logs"

for folder in[
    DATA_DIR,
    CLEANED_DIR,
    REJECTED_DIR,
    REPORTS_DIR,
    LOG_DIR
]:
    folder.mkdir(parents=True, exist_ok=True)
    
