import pandas as pd
from config.logging_config import logger
 
def generate_analytics(df,employees,departments):
    logger.info("Generating analytical reports")
    reports = {}
 
    # Merge employee and department information
    staff = pd.merge(
        employees,
        departments,
        on="department_id",
        how="inner"
    )
 
    # Select latest available salary month
    latest_month = (df["salary_date"].dt.to_period("M").max())
 
    current = df[df["salary_date"].dt.to_period("M")== latest_month].copy()
    current = pd.merge(
        current,
        staff,
        on="employee_id",
        how="inner"
    ).rename(columns={"location": "office_location"})

    salary_history = df.copy()
    salary_history["salary_year"] = salary_history["salary_date"].dt.year
    salary_history["salary_month"] = salary_history["salary_date"].dt.month
 
    # 1. Total number of employees
    reports["01_total_employees"] = pd.DataFrame({
        "total_employees": [staff["employee_id"].nunique()]})
 
    # 2. Department-wise employee count
    reports["02_department_employee_count"] = (
        staff.groupby("department_name")[
            "employee_id"
        ]
        .nunique()
        .reset_index(name="employee_count")
    )
 
    # 3. Department-wise total salary
    reports["03_department_total_salary"] = (
        current.groupby("department_name")[
            "net_salary"
        ]
        .sum()
        .reset_index(name="total_salary")
    )
 
    # 4. Department-wise average salary
    reports["04_department_average_salary"] = (
        current.groupby("department_name")[
            "net_salary"
        ]
        .mean()
        .reset_index(name="average_salary")
    )
 
    # 5. Department-wise maximum salary
    reports["05_department_max_salary"] = (current.groupby("department_name")["net_salary"]
        .max()
        .reset_index(name="maximum_salary")
    )
 
    # 6. Department-wise minimum salary
    reports["06_department_min_salary"] = (current.groupby("department_name")["net_salary"]
        .min()
        .reset_index(name="minimum_salary")
    )
 
    # 7. Department-wise total bonus
    reports["07_department_total_bonus"] = (current.groupby("department_name")["bonus"]
        .sum()
        .reset_index(name="total_bonus")
    )
 
    # 8. Department-wise total deductions
    reports["08_department_total_deductions"] = (current.groupby("department_name")["deduction"]
        .sum()
        .reset_index(name="total_deduction")
    )
 
    # 9. Department-wise average experience
    reports["09_department_avg_experience"] = (staff.groupby("department_name")["experience"]
        .mean()
        .reset_index(name="average_experience")
    )
 
    # 10. Departments having more than 3 employees
    employee_count = (reports["02_department_employee_count"])
 
    reports["10_having_employee_count"] = (employee_count[employee_count["employee_count"] > 3])
 
    # 11. Departments having average salary > 70000
    average_salary = (reports["04_department_average_salary"])
 
    reports["11_having_average_salary"] = (average_salary[average_salary["average_salary"] > 70000]
    )
 
    # 12. Departments having total salary > 200000
    total_salary = (reports["03_department_total_salary"])
 
    reports["12_having_total_salary"] = (total_salary[total_salary["total_salary"] > 200000])
 
    # 13. Departments having experience > 3 years
    experience = (
        reports["09_department_avg_experience"]
    )
 
    reports["13_having_average_experience"] = (
        experience[
            experience["average_experience"] > 3
        ]
    )
 
    # Create salary ranking within departments
    ranked = current.copy()
 
    ranked["salary_rank"] = (
        ranked.groupby("department_name")[
            "net_salary"
        ]
        .rank(
            method="dense",
            ascending=False
        )
    )
 
    # 14. Highest-paid employee in each department
    reports["14_highest_paid_employee"] = ranked[
        ranked["salary_rank"] == 1
    ]
 
    # 15. Second-highest distinct salary
    reports["15_second_highest_salary"] = ranked[
        ranked["salary_rank"] == 2
    ]
 
    # 16. Top 5 highest-paid employees
    reports["16_top_five_employees"] = (
        current.sort_values(
            "net_salary",
            ascending=False
        ).head(5)
    )
 
    # 17. Location-wise employee count
    reports["17_location_employee_count"] = (
        staff.groupby("location")[
            "employee_id"
        ]
        .nunique()
        .reset_index(name="employee_count")
    )
 
    # 18. Location-wise average salary
    reports["18_location_average_salary"] = (
        current.groupby("office_location")[
            "net_salary"
        ]
        .mean()
        .reset_index(name="average_salary")
    )
 
    # 19. Gender-wise employee count
    reports["19_gender_employee_count"] = (
        staff.groupby("gender")[
            "employee_id"
        ]
        .nunique()
        .reset_index(name="employee_count")
    )
 
    # 20. Gender-wise average salary
    reports["20_gender_average_salary"] = (
        current.groupby("gender")[
            "net_salary"
        ]
        .mean()
        .reset_index(name="average_salary")
    )
 
    # 21. Department and gender-wise count
    reports["21_department_gender_count"] = (
        staff.groupby([
            "department_name",
            "gender"
        ])["employee_id"]
        .nunique()
        .reset_index(name="employee_count")
    )
 
    # 22. Year-wise employee joining count
    reports["22_year_wise_joining"] = (
        staff.groupby("joining_year")[
            "employee_id"
        ]
        .nunique()
        .reset_index(name="employee_count")
    )
 
    # 23. Month-wise salary expenditure
    reports["23_monthly_salary_expenditure"] = (
        salary_history.groupby([
            "salary_year",
            "salary_month"
        ])["net_salary"]
        .sum()
        .reset_index(name="total_salary")
    )
 
    # 24. Salary category-wise employee count
    reports["24_salary_category_count"] = (
        current.groupby("salary_category")[
            "employee_id"
        ]
        .nunique()
        .reset_index(name="employee_count")
    )
 
    # 25. Employees earning above department average
    comparison = current.copy()
 
    comparison["department_avg_salary"] = (
        comparison.groupby("department_name")[
            "net_salary"
        ].transform("mean")
    )
 
    reports["25_above_department_average"] = (
        comparison.loc[
            comparison["net_salary"] >
            comparison["department_avg_salary"]
        ]
    )
 
    # 26. Department and location pivot table
    reports["26_department_location_pivot"] = (
        pd.pivot_table(
            staff,
            index="department_name",
            columns="location",
            values="employee_id",
            aggfunc="nunique",
            fill_value=0
        ).reset_index()
    )
 
    # 27. Department and gender salary pivot
    reports["27_department_gender_pivot"] = (
        pd.pivot_table(
            current,
            index="department_name",
            columns="gender",
            values="net_salary",
            aggfunc="mean"
        ).reset_index()
    )
 
    # 28. Department contribution to payroll
    payroll = (
        current.groupby("department_name")[
            "net_salary"
        ]
        .sum()
        .reset_index(name="department_payroll")
    )
 
    total_payroll = payroll[
        "department_payroll"
    ].sum()
 
    if total_payroll > 0:
 
        payroll["payroll_percentage"] = (
            payroll["department_payroll"] /
            total_payroll * 100
        )
 
    else:
 
        payroll["payroll_percentage"] = 0
 
    reports["28_payroll_percentage"] = payroll
 
    # 29. Employee salary ranking
    reports["29_employee_salary_rank"] = (
        ranked.sort_values([
            "department_name",
            "salary_rank"
        ])
    )
 
    # 30. Annualized payroll vs department budget
    annual_payroll = (
        current.groupby("department_id")[
            "annual_salary"
        ]
        .sum()
        .reset_index(name="annual_payroll")
    )
 
    budget_report = pd.merge(
        departments[[
            "department_id",
            "department_name",
            "department_budget"
        ]],
        annual_payroll,
        on="department_id",
        how="left"
    )
 
    budget_report["annual_payroll"] = (
        budget_report["annual_payroll"].fillna(0)
    )
 
    budget_report["remaining_budget"] = (
        budget_report["department_budget"] -
        budget_report["annual_payroll"]
    )
 
    budget_report["budget_status"] = (
        budget_report["remaining_budget"].apply(
            lambda value:
                "Over Budget"
                if value < 0
                else "Within Budget"
        )
    )
 
    reports["30_department_budget_analysis"] = (
        budget_report
    )
 
    logger.info(
        f"Generated {len(reports)} analytics reports"
    )
 
    return reports
