from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from core.database import get_db
from .repository import EmployeeRepository
from .service import EmployeeService
from .schemas import EmployeeCreate, EmployeeResponse
from typing import List

router = APIRouter()

@router.post("/", response_model=EmployeeResponse)
async def create_employee(
    data: EmployeeCreate,
    db: AsyncSession = Depends(get_db),
):
    repo = EmployeeRepository(db)
    service = EmployeeService(repo)
    return await service.create_employee(data.model_dump())


@router.get("/", response_model=List[EmployeeResponse])
async def filter_employees(
    department: str | None = Query(None),
    email: str | None = Query(None),
    db: AsyncSession = Depends(get_db),
):
    repo = EmployeeRepository(db)
    service = EmployeeService(repo)
    return await service.filter_employees(department, email)