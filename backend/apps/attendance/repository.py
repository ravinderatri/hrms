
import datetime

from apps.employees.models import Employee
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select,func
from .models import Attendance

class AttendanceRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def check_in(self, employee_id: int):
        attendance = Attendance(employee_id=employee_id)
        self.db.add(attendance)
        await self.db.commit()
        await self.db.refresh(attendance)
        return attendance

    async def check_out(self, employee_id: int):
        result = await self.db.execute(
            select(Attendance)
            .where(Attendance.employee_id == employee_id)
            .order_by(Attendance.id.desc())
        )
        attendance = result.scalar_one()

        attendance.check_out = datetime.datetime.utcnow()
        await self.db.commit()
        return attendance
    
    async def today_summary(self, department: str | None = None):

        today = datetime.date.today()
        start = datetime.datetime.combine(today, datetime.time.min)
        next_day = start + datetime.timedelta(days=1)

        # -----------------------
        # TOTAL EMPLOYEES
        # -----------------------
        employee_query = select(func.count(Employee.id))

        if department:
            employee_query = employee_query.where(
                Employee.department == department
            )

        total_employees = (await self.db.execute(employee_query)).scalar() or 0

        # -----------------------
        # PRESENT TODAY
        # -----------------------
        present_query = (
            select(func.count(func.distinct(Attendance.employee_id)))
            .where(
                Attendance.check_in >= start,
                Attendance.check_in < next_day,
            )
        )

        if department:
            present_query = present_query.join(
                Employee,
                Employee.id == Attendance.employee_id,
            ).where(Employee.department == department)

        total_present = (await self.db.execute(present_query)).scalar() or 0

        # -----------------------
        # CHECKED OUT TODAY
        # -----------------------
        checkout_query = (
            select(func.count(Attendance.id))
            .where(
                Attendance.check_in >= start,
                Attendance.check_in < next_day,
                Attendance.check_out.isnot(None),
            )
        )

        if department:
            checkout_query = checkout_query.join(
                Employee,
                Employee.id == Attendance.employee_id,
            ).where(Employee.department == department)

        total_checkout = (await self.db.execute(checkout_query)).scalar() or 0

        total_absent = total_employees - total_present

        return {
            "date": str(today),
            "total_employees": total_employees,
            "present_today": total_present,
            "checked_out_today": total_checkout,
            "absent_today": total_absent,
        }