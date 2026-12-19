import pandas as pd
from config.logging_config import logger


def clean_sapces(df):
    df = df.copy()

    for column in df.columns:
        if pd.api.types.is_object_dtype(df[column]):
            df[column] = df[column].apply(
                lambda value: value.strip() if isinstance(value, str) else value
            )

    return df


def clean_employess(df):
    logger.info("Cleaning employee dataset")
    df = clean_sapces(df)

    df["employee_id"] = df["employee_id"].str.upper()
    df["employee_name"] = df["employee_name"].str.upper()
    df["gender"] = df["gender"].str.lower().replace(
        {"m": "Male", "male": "Male", "f": "Female", "female": "Female"}
    )
    df["joining_date"]=pd.to_datetime(
        df["joining_date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )
    df["experience"]=pd.to_numeric(
        df["experience"],
        errors="coerce"
    )
    df['experience'] = df['experience'].mask(df['experience'] < 0, pd.NA)
    return df
    
def clean_departments(df):
    logger.info("Cleaning department dataset")
    df = clean_sapces(df)

    df["department_id"] = df["department_id"].str.upper()
    df["department_name"] = df["department_name"].str.title()
    df["location"] = df["location"].str.title()
    df["department_budget"] = pd.to_numeric(
        df["department_budget"],
        errors="coerce"
    )
    df['department_budget'] = df['department_budget'].mask(df['department_budget'] < 0, pd.NA)
    return df

def clean_salaries(df):
    logger.info("Cleaning salary dataset")
    df = clean_sapces(df)

    df["salary_id"]=(
        df["salary_id"].str.upper()
    )
    df["employee_id"]=(
        df["employee_id"].str.upper()
    )
    df["bonus"]=df["bonus"].fillna("0")
    df["deduction"]=(
        df["deduction"].fillna("0")
    )

   
    numeric_columns=[
        "basic_salary",
        "bonus",
        "deduction"
        
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df["salary_date"]=pd.to_datetime(
        df["salary_date"],
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )
    df['bonus'] = df['bonus'].mask(df['bonus'] < 0, pd.NA)
    df['basic_salary'] = df['basic_salary'].mask(df['basic_salary'] < 0, pd.NA)


    return df

     

