import pandas as pd
import numpy as np

from config.logging_config import logger

def add_rejection_reason(df, condition, reason):
    condition = condition.fillna(False)
    df.loc[condition, "rejected_reason"] = (
        df.loc[condition, "rejected_reason"] + reason + ";"
    )

def seperate_records(df):
    valid_records=df[
        df["rejected_reason"]==""
    ].copy()

    rejected_records=df[
        df["rejected_reason"] !=""
    ].copy()

    valid_records=valid_records.drop(
        columns=["rejected_reason"]
    )

    return valid_records,rejected_records

def reject_duplicates(df,columns,reason):

    valid_rows=df[
        df["rejected_reason"]==""
    ]
    duplicate_indexes=valid_rows[
        valid_rows.duplicated(
            subset=columns,
            keep="first"
        )
    ].index

    df.loc[
        duplicate_indexes,
        "rejected_reason"
    ]+= reason +";"

def validate_departments(df):
    logger.info("validating departments")
    df=df.copy()
    df["rejected_reason"]=""

    valid_id=df["department_id"].str.fullmatch(
        r"D\d{2}",
        na=False
    )

    add_rejection_reason(
        df,
        ~valid_id,
        "invalid department ID"
    )
    add_rejection_reason(
        df,
        df["department_name"].isna(),
        "Missing department name"
    )
    add_rejection_reason(
    df,
    df["location"].isna(),
    "Missing Location"
    )

    valid_budget=(
    df["department_budget"].notna()&
    np.isfinite(df["department_budget"])&
    df["department_budget"].gt(0)
    )
    add_rejection_reason(
    df,
    ~valid_budget,
    "Invalid department budget"
    )

    reject_duplicates(
    df,
    ["department_id"],
    "Duplicate departmnet ID"
    )
    return seperate_records(df)

def validate_employees(df,departments):
    logger.info("Validating employees")
    df=df.copy()
    df["rejected_reason"]=""

    valid_id=df["employee_id"].str.fullmatch(
        r"E\d{3}",
        na=False
    )
    add_rejection_reason(
        df,
        ~valid_id,
        "invalid employee ID"
    )
    
    valid_name=(
        df["employee_name"].notna()&
        df["employee_name"].ne("")
    )

    add_rejection_reason(
        df,
        ~valid_name,
        "missing employee name"

    )

    valid_gender=df["gender"].isin(
        ["Male","Female"]
    )
    add_rejection_reason(
        df,
        ~valid_gender,
        "invalid gender"
    )

    add_rejection_reason(
        df,
        df["joining_date"].isna(),
        "invalid joining date"
    )
    
    valid_experience=(
        df["experience"].notna()&
        np.isfinite(df["experience"])&
        df["experience"].ge(0)
    )
    add_rejection_reason(
        df,
        ~valid_experience,
        "invalid experience"
    )
    valid_department_format=(
        df["department_id"].str.fullmatch(
            r"D\d{2}",
            na=False
        )
    )

    add_rejection_reason(
        df,
        ~valid_department_format,
        "Invalid department ID format"
    )
    valid_department=df["department_id"].isin(
    departments["department_id"])
    add_rejection_reason(
        df,
        ~valid_department,
        "Department ID does not exist"
    )
    
    reject_duplicates(
        df,
        ["employee_id"],
        "Duplicate employee ID"
    )
    return seperate_records(df)

def validate_salaries(df,employees):
    logger.info("Validating salaries")
    df=df.copy()
    df["rejected_reason"]=""

    valid_id=df["salary_id"].str.fullmatch(
        r"S\d{3}",
        na=False
    )

    add_rejection_reason(
        df,
        ~valid_id,
        "invalid salary ID"
    )

    valid_employee=df["employee_id"].str.fullmatch(
        r"E\d{3}",
        na=False
    )
    add_rejection_reason(
        df,
        ~valid_employee,
        "invalid employee ID format"
    )

    valid_employee=df["employee_id"].isin(
        employees["employee_id"]
    )
    add_rejection_reason(
        df,
        ~valid_employee,
        "employee ID does not exist"
    )
    valid_salary=(
        df["basic_salary"].notna()&
        np.isfinite(df["basic_salary"])&
        df["basic_salary"].gt(0)
    )
    add_rejection_reason(
        df,
        ~valid_salary,
        "invalid basic salary"
    )
    valid_bonus=(
        df["bonus"].notna()&
        np.isfinite(df["bonus"])&
        df["bonus"].gt(0)
    )
    add_rejection_reason(
        df,
        ~valid_bonus,
        "Invalid bonus"
    )
    valid_deduction=(
        df["deduction"].notna()&
        np.isfinite(df["deduction"])&
        df["deduction"].ge(0)
    )
    add_rejection_reason(
        df,
        ~valid_deduction,
        "invalid deduction"
    )
    invalid_deduction=df["deduction"].gt(
        df["basic_salary"]+df["bonus"]
    )
    add_rejection_reason(
        df,
        invalid_deduction,
        "Deduction exceeds gross salary"
    )
    add_rejection_reason(
        df,
        df["salary_date"].isna(),
        "invalid salary date"
    )
    reject_duplicates(
        df,
        ["salary_id"],
        "duplicates salary id"
    )
    df["salary_month"]=(
        df["salary_date"].dt.to_period("M")
    )
    reject_duplicates(
        df,
        ["employee_id","salary_month"],
        "duplicate monthly salary"
    )
    df=df.drop(columns=["salary_month"])
    
    return seperate_records(df)
