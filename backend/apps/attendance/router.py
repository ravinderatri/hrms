from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from fastapi import Query
from core.database import get_db
from .repository import AttendanceRepository
from .service import AttendanceService

router = APIRouter()

@router.post("/check-in/{employee_id}")
async def check_in(employee_id: int, db: AsyncSession = Depends(get_db)):
    repo = AttendanceRepository(db)
    service = AttendanceService(repo)
    return await service.mark_check_in(employee_id)


@router.post("/check-out/{employee_id}")
async def check_out(employee_id: int, db: AsyncSession = Depends(get_db)):
    repo = AttendanceRepository(db)
    service = AttendanceService(repo)
    return await service.mark_check_out(employee_id)


@router.get("/summary")
async def attendance_summary(
    department: str | None = Query(None),
    db: AsyncSession = Depends(get_db),
):
    repo = AttendanceRepository(db)
    return await repo.today_summary(department)