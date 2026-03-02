from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from .models import Employee

class EmployeeRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, data: dict):
        employee = Employee(**data)
        self.db.add(employee)
        await self.db.commit()
        await self.db.refresh(employee)
        return employee

    async def filter(self, department=None, email=None):
        query = select(Employee)

        if department:
            query = query.where(Employee.department == department)

        if email:
            query = query.where(Employee.email == email)

        result = await self.db.execute(query)
        return result.scalars().all()
    
    async def get_by_email(self, email: str):
        result = await self.db.execute(
            select(Employee).where(Employee.email == email)
        )
        return result.scalar_one_or_none()