from typing import List

from pydantic import BaseModel, EmailStr
from datetime import datetime

class EmployeeCreate(BaseModel):
    name: str
    email: EmailStr
    department: str


class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: str
    department: str
    created_at: datetime

    class Config:
        from_attributes = True


class EmployeeListResponse(BaseModel):
    message: str
    count: int
    data: List[EmployeeResponse]