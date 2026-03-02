from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, DateTime
from core.database import Base
import datetime

class Attendance(Base):
    __tablename__ = "attendance"

    id: Mapped[int] = mapped_column(primary_key=True)
    employee_id: Mapped[int] = mapped_column(
        ForeignKey("employees.id")
    )

    check_in: Mapped[datetime.datetime] = mapped_column(
        default=datetime.datetime.utcnow
    )

    check_out: Mapped[datetime.datetime | None] = mapped_column(
        nullable=True
    )