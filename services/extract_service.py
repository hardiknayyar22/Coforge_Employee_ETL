import pandas as pd 
from config.settings import DATA_DIR
from config.logging_config import logger

def extract_data():
    logger.info("Data extracrtion started")

    employees=pd.read_csv(DATA_DIR/"employees.csv",dtype="string")
    departments=pd.read_csv(DATA_DIR/"departments.csv",dtype="string")
    salaries=pd.read_csv(DATA_DIR/"salaries.csv",dtype="string")

    logger.info(f"employees extracted: {len(employees)}")
    logger.info(f"departments extracted: {len(departments)}")
    logger.info(f"salaries extracted: {len(salaries)}")

    return employees, departments, salaries
