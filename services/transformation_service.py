import pandas as pd
import numpy as np
 
from config.logging_config import logger
 
def transform_salaries(df):
 
    logger.info("Transforming salary dataset")
 
    df = df.copy()
 
    df["gross_salary"] = (
        df["basic_salary"] + df["bonus"]
    )
 
    df["net_salary"] = (
        df["gross_salary"] - df["deduction"]
    )
 
    df["annual_salary"] = (
        df["net_salary"] * 12
    )
 
    conditions =[
        df["net_salary"] >= 80000,
        df["net_salary"] >=50000
    ]
 
    categories = [
        "High",
        "Medium"
    ]
 
    df["salary_category"] = np.select(
        conditions,
        categories,
        default="Low"
    )
 
    return df
 
def get_experience_category(experience):
    if experience < 2:
 
        return "Junior"
 
    elif experience <=5:
        return "Intermediate"
 
    else:
        return "Senior"
 
def transform_employees(df):
    df = df.copy()
 
    df["joining_year"] = (
        df["joining_date"].dt.year
    )
 
    df["joining_month"] = (
        df["joining_date"].dt.month
    )
 
    df["experience_category"] = (
        df["experience"].apply(
            get_experience_category
        )
    )
 
    return df
 
def merge_datasets(employees, departments, salaries):
    logger.info("Merging all datasets")
 
    employee_department = pd.merge(
        employees,
        departments,
        on="department_id",
        how="inner"
    )
 
    consolidated = pd.merge(
        employee_department,
        salaries,
        on="employee_id",
        how="inner"
    )
 
    consolidated["salary_year"] = (
        consolidated["salary_date"].dt.year
    )
 
    consolidated["salary_month"] = (
            consolidated["salary_date"].dt.month
        )
 
    consolidated = consolidated.rename(
        columns={
            "location":"office_location"
        }
    )
 
    first_columns = [
        "employee_id",
        "employee_name",
        "department_id",
        "department_name",
        "office_location"
    ]
 
    remaining_columns = [
        column
        for column in consolidated.columns
        if column not in first_columns
    ]
 
    consolidated = consolidated[
        first_columns + remaining_columns
    ]
 
    consolidated = consolidated.sort_values(
        by="net_salary",
        ascending=False
    )
 
    return consolidated.reset_index(drop=True)
 
 
def perform_join_operation(
        employees,
        departments,
        salaries
):
 
    inner_join = pd.merge(
        employees,
        departments,
        on="department_id",
        how="inner"
    )
 
    left_join = pd.merge(
        employees,
        salaries,
        on="employee_id",
        how="left"
    )
 
    right_join = pd.merge(
        employees,
        departments,
        on="department_id",
        how="right",
        indicator=True
    )
 
    outer_join = pd.merge(
        employees,
        departments,
        on="department_id",
        how="outer",
        indicator=True
    )
 
    employees_without_salary = left_join[
        left_join["_merge"] == "left_only"
    ]
 
    departments_without_employees = right_join[
        right_join["_merge"] == "right_only"
    ]
 
 
    return {
        "inner_join": inner_join,
        "left_join": left_join,
        "right_join": right_join,
        "outer_join": outer_join,
        "employees_without_salary":employees_without_salary,
        "departments_without_employees": departments_without_employees
    }
