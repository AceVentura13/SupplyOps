from datetime import datetime
from pydantic import BaseModel


class ScenarioOut(BaseModel):
    id: int
    name: str
    created_at: datetime

    liters_per_100km: float
    weightp: float
    empty_kg: float
    full_kg: float
    crew_size: int
    unit_quantity: int
    distance: float
    cargo_weight: float

    fuel_per_trip_l: float
    payload_per_trip_kg: float
    trips: int
    total_fuel_l: float
    convoy_weight_kg: float
    total_crew: int

    model_config = {"from_attributes": True}


class ScenarioCreate(BaseModel):
    name: str
    liters_per_100km: float
    weightp: float
    empty_kg: float
    full_kg: float
    crew_size: int
    unit_quantity: int
    distance: float
    cargo_weight: float