from config.logging_config import logger
from services.extract_service import extract_data
from services.exploration_service import explore_data
from services.cleaning_service import (
    clean_employees,
    clean_departments,
    clean_salaries
)
 
from services.validation_service import (
    validate_employees,
    validate_departments,
    validate_salaries
)
 
from services.transformation_service import (
    transform_employees,
    transform_salaries,
    merge_datasets,
    perform_join_operations
)
 
from services.analytics_service import (
    generate_analytics
)
 
from services.load_service import (
    save_cleaned_data,
    save_rejected_data,
    save_reports,
    save_summary,
    load_into_database
)
 
def execute_etl():
 
    try:
 
        logger.info("ETL pipeline started")
 
        # STEP 1: EXTRACT DATA
        employees, departments, salaries = extract_data()
 
        # Store original record counts
        employee_count = len(employees)
 
        department_count = len(departments)
 
        salary_count = len(salaries)
 
        # STEP 2: EXPLORE DATA
        explore_data(employees, "Employees")
 
        explore_data(departments, "Departments")
 
        explore_data(salaries, "Salaries")
 
        # STEP 3: CLEAN DATA
        employees = clean_employees(employees)
 
        departments = clean_departments(departments)
 
        salaries = clean_salaries(salaries)
 
        # STEP 4: VALIDATE DEPARTMENTS
        valid_departments, rejected_departments = (
            validate_departments(departments)
        )
 
        # STEP 5: VALIDATE EMPLOYEES
        valid_employees, rejected_employees = (
            validate_employees(
                employees,
                valid_departments
            )
        )
 
        # STEP 6: VALIDATE SALARIES
        valid_salaries, rejected_salaries = (
            validate_salaries(
                salaries,
                valid_employees
            )
        )
 
        # STEP 7: TRANSFORM EMPLOYEES
        valid_employees = transform_employees(
            valid_employees
        )
 
        # STEP 8: TRANSFORM SALARIES
        valid_salaries = transform_salaries(
            valid_salaries
        )
 
        # STEP 9: MERGE DATASETS
        consolidated = merge_datasets(
            valid_employees,
            valid_departments,
            valid_salaries
        )
 
        # STEP 10: PERFORM JOIN OPERATIONS
        join_reports = perform_join_operations(
            valid_employees,
            valid_departments,
            valid_salaries
        )
 
        # STEP 11: GENERATE ANALYTICS
        analytics_reports = generate_analytics(
            consolidated,
            valid_employees,
            valid_departments
        )
 
        # STEP 12: LOAD INTO MYSQL DATABASE
        loaded = load_into_database(
            valid_employees,
            valid_departments,
            valid_salaries
        )
 
        # STEP 13: SAVE CLEANED RECORDS
        save_cleaned_data(
            valid_employees,
            valid_departments,
            valid_salaries,
            consolidated
        )
 
        # STEP 14: SAVE REJECTED RECORDS
        save_rejected_data(
            rejected_employees,
            rejected_departments,
            rejected_salaries
        )
 
        # STEP 15: SAVE ANALYTICAL REPORTS
        save_reports(analytics_reports)
 
        save_reports(join_reports)
 
        # STEP 16: CREATE ETL SUMMARY
        summary = {
 
            "status": "success",
 
            "message": "ETL pipeline executed successfully",
 
            "employees": {
                "extracted": employee_count,
                "cleaned": len(valid_employees),
                "rejected": len(rejected_employees),
                "loaded": loaded["employees"]
            },
 
            "departments": {
                "extracted": department_count,
                "cleaned": len(valid_departments),
                "rejected": len(rejected_departments),
                "loaded": loaded["departments"]
            },
 
            "salaries": {
                "extracted": salary_count,
                "cleaned": len(valid_salaries),
                "rejected": len(rejected_salaries),
                "loaded": loaded["salaries"]
            },
 
            "consolidated_records": len(consolidated),
 
            "analytics_reports": len(analytics_reports)
        }
 
        # Save summary into JSON file
        save_summary(summary)
 
        logger.info(
            "ETL pipeline completed successfully"
        )
 
        # Return summary to FastAPI
        return summary
 
    except Exception:
 
        logger.exception(
            "ETL pipeline execution failed"
        )
 
        raise
