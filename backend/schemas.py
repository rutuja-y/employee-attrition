from pydantic import BaseModel

class EmployeeData(BaseModel):
    Age: int
    Gender: str
    MaritalStatus: str
    Education: int
    EducationField: str
    DistanceFromHome: int
    JobRole: str
    JobLevel: int
    Department: str
    BusinessTravel: str
    MonthlyIncome: int
    PercentSalaryHike: int
    StockOptionLevel: int
    TotalWorkingYears: int
    YearsAtCompany: int
    YearsInCurrentRole: int
    YearsWithCurrManager: int
    JobSatisfaction: int
    EnvironmentSatisfaction: int
    WorkLifeBalance: int
    OverTime: str
