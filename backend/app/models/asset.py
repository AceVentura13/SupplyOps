from enum import StrEnum

from sqlalchemy import Enum as SAEnum, Float, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base

class AssetCategory(StrEnum):
   PERSONNEL = "personnel"
   COMBAT_VEHICLE = "combat_vehicle"
   SUPPLY_TRUCK = "supply_truck"

class Asset(Base):
   __tablename__ = "assets"

   id: Mapped[int] = mapped_column(primary_key= True)
   user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete= "CASCADE"), index= True, nullable= True)
   name: Mapped[str] = mapped_column(String(120), nullable= False)
   category: Mapped[AssetCategory] = mapped_column(nullable= False)
   fuel_per_100km: Mapped[float] = mapped_column(Float, default= 0.0, nullable= False)
   payload_capacity_kg: Mapped[float] = mapped_column(Float, default= 0.0, nullable= False)
   unit_weight_kg: Mapped[float] = mapped_column(Float, default= 0.0, nullable= False)
   crew_size: Mapped[int] = mapped_column(Integer, default= 1, nullable= False)
