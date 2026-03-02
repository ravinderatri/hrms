
from .repository import AttendanceRepository

class AttendanceService:

    def __init__(self, repo: AttendanceRepository):
        self.repo = repo

    async def mark_check_in(self, employee_id: int):
        return await self.repo.check_in(employee_id)

    async def mark_check_out(self, employee_id: int):
        return await self.repo.check_out(employee_id)
    
    async def get_today_summary(self, department=None):
        return await self.repo.get_today_summary(department)