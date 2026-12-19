from pydantic import BaseModel

class DatasetSummary(BaseModel):
    extracted:int
    cleaned:int
    rejected:int
    loaded:int

class ETLResponse(BaseModel):
    status:str
    message:str
    employees:DatasetSummary
    departments:DatasetSummary
    salaries:DatasetSummary
    consolidated_records:int
    analytics_reports=int

    
