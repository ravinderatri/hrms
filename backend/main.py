from fastapi import FastAPI
from core.database import engine, Base
from apps.employees.router import router as employee_router
from apps.attendance.router import router as attendance_router

app = FastAPI(title="HRMS API", version="1.0.0")
@app.on_event("startup")
async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
app.include_router(employee_router, prefix="/employees", tags=["Employees"])
app.include_router(attendance_router, prefix="/attendance", tags=["Attendance"])