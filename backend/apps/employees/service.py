from fastapi import HTTPException, status
from .repository import EmployeeRepository

class EmployeeService:

    def __init__(self, repo: EmployeeRepository):
        self.repo = repo

    async def create_employee(self, data):
        existing = await self.repo.get_by_email(data["email"])
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Employee with this email already exists."
            )

        employee = await self.repo.create(data)

        return {
            "message": "Employee created successfully.",
            "data": employee
        }

    async def filter_employees(self, department=None, email=None):
        existing = await self.repo.filter(department, email)
        if not existing:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                detail="Now Employee found!")
        return existing