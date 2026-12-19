import json
from config.database import Base, engine
from models.department import Department
from models.employee import Employee
from models.salary import Salary

from config.settings import(
    CLEANED_DIR,
    REJECTED_DIR,
    REPORTS_DIR
)
from config.logging_config import logger

def save_cleaned_data(
        employees,
        departments,
        salaries,
        consolidated
):
    employees.to_csv(
        CLEANED_DIR/"employees_cleaned.csv",
        index=False
    )
    departments.to_csv(
        CLEANED_DIR/"departments_cleaned.csv",
        index=False
    )
    salaries.to_csv(
        CLEANED_DIR/"salaries_cleaned.csv",
        index=False
    )
    consolidated.to_csv(
        CLEANED_DIR/"consolidate_cleaned.csv",
        index=False
    )
    logger.info("cleaned csv files generated")

def save_rejected_data(
    employees,
    departments,
    salaries    
):
    employees.to_csv(
        REJECTED_DIR/"employees_rejected.csv",
        index=False
    )
    departments.to_csv(
        REJECTED_DIR/"departments_rejected.csv",
        index=False
    )
    salaries.to_csv(
        REJECTED_DIR/"salaries_rejected.csv",
        index=False
    )
    logger.info("rejected csv files generated")

def save_reports(reports):
    for report_name,dataframe in reports.items():
        dataframe.to_csv(
            REPORTS_DIR/f"{report_name}.csv",
            index=False
        )
    logger.info("analytical reports generated")

def save_summary(summary):
    with open(
        REPORTS_DIR/"etl_summary.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(
            summary,
            file,
            indent=4
        )
def load_into_database(
    employees,
    departments,
    salaries
):
    
    logger.info("loading date into mysql")
    Base.metadata.create_all(
        bind=engine,
        tables=[
            Department.__table__,
            Employee.__table__,
            Salary.__table__,
        ],
    )

    employeee_columns=[
        "employee_id",
        "employee_name",
        "department_id",
        "gender",
        "joining_date",
        "experience"
    ]
    
    departments_columns=[
        "department_id",
        "department_name",
        "location",
        "department_budget"
    ]

    salary_columns=[
        "salary_id",
        "employee_id",
        "basic_salary",
        "bonus",
        "deduction",
        "salary_date",
        "gross_salary",
        "net_salary",
        "annual_salary",
        "salary_category"
    ]
    employee_data=employees[employeee_columns].copy()
    department_data=departments[departments_columns].copy()
    salary_data=salaries[salary_columns].copy()

    employee_data["joining_date"]=(
        employee_data["joining_date"].dt.date
    )
    salary_data["salary_date"]=(
        salary_data["salary_date"].dt.date
    )
    with engine.begin() as connection:
        connection.exec_driver_sql(
            "DELETE FROM salaries"
        )
        connection.exec_driver_sql(
            "DELETE FROM employees"
        )
        connection.exec_driver_sql(
            "DELETE FROM departments"
        )

        department_data.to_sql(
            name="departments",
            con=connection,
            if_exists="append",
            index=False
        )
        employee_data.to_sql(
            name="employees",
            con=connection,
            if_exists="append",
            index=False        
        )
        salary_data.to_sql(
            name="salaries",
            con=connection,
            if_exists="append",
            index=False        
        )
    logger.info("database loading completed")

    return {
        "employees":len(employee_data),
        "departments":len(department_data),
        "salaries":len(salary_data)
    }

    
