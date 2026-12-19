import logging
from pathlib import Path

from services.extract_service import extract_data
from services.exploration_service import explore_data
from services.cleaning_service import clean_employess, clean_departments, clean_salaries
from services.validation_service import validate_employees, validate_departments, validate_salaries
from services.transformation_service import transform_employees, transform_salaries, merge_datasets
from services.load_service import save_cleaned_data, save_rejected_data, save_reports, save_summary, load_into_database
from services.analytics_service import generate_analytics
employees, departments, salaries = extract_data()

explore_data(employees, "Employees")
explore_data(departments, "Departments")
explore_data(salaries, "Salaries")

employees = clean_employess(employees)
departments = clean_departments(departments)
salaries = clean_salaries(salaries)

departments, _ = validate_departments(departments)
employees, _ = validate_employees(employees, departments)
salaries, _ = validate_salaries(salaries, employees)

employees = transform_employees(employees)
salaries = transform_salaries(salaries)
merged_data = merge_datasets(employees, departments, salaries)


print(merged_data)
print(employees)
print(departments)
print(salaries)
print(merged_data)
#loaded_database = load_into_database(employees, departments, salaries)
#print(loaded_database)
reports = generate_analytics(salaries, employees, departments)
 
for key, value in reports.items():
    print(key)
    print(value)

