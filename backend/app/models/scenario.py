from datetime import datetime, timezone

from sqlalchemy import String, Float, Integer, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Scenario(Base):
    __tablename__ = "scenarios"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    # Входные параметры
    liters_per_100km: Mapped[float] = mapped_column(Float, nullable=False)
    weightp: Mapped[float] = mapped_column(Float, nullable=False)
    empty_kg: Mapped[float] = mapped_column(Float, nullable=False)
    full_kg: Mapped[float] = mapped_column(Float, nullable=False)
    crew_size: Mapped[int] = mapped_column(Integer, nullable=False)
    unit_quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    distance: Mapped[float] = mapped_column(Float, nullable=False)
    cargo_weight: Mapped[float] = mapped_column(Float, nullable=False)

    # Результат расчёта
    fuel_per_trip_l: Mapped[float] = mapped_column(Float, nullable=False)
    payload_per_trip_kg: Mapped[float] = mapped_column(Float, nullable=False)
    trips: Mapped[int] = mapped_column(Integer, nullable=False)
    total_fuel_l: Mapped[float] = mapped_column(Float, nullable=False)
    convoy_weight_kg: Mapped[float] = mapped_column(Float, nullable=False)
    total_crew: Mapped[int] = mapped_column(Integer, nullable=False)