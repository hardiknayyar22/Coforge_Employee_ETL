from datetime import date
from pydantic import BaseModel, ConfigDict

class EmployeeResponse(BaseModel):
    employee_id:str
    employee_name:str
    department_id:str
    gender:str
    joining_date:date
    experience:float
    model_config = ConfigDict(from_attributes=True)
