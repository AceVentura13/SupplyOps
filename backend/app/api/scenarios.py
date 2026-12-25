from math import ceil

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.models.scenario import Scenario
from app.db.session import get_db
from app.schemas.scenario_result import ScenarioCreate, ScenarioOut

router = APIRouter(prefix="/scenarios", tags=["scenarios"])


@router.post("", response_model=ScenarioOut, status_code=201)
def create_scenario(data: ScenarioCreate, db: Session = Depends(get_db)):
    trip_km = data.distance * 2
    fuel_per_trip = trip_km / 100 * data.liters_per_100km
    payload_per_trip = data.unit_quantity * data.weightp
    trips = ceil(data.cargo_weight / payload_per_trip)
    convoy_weight = data.unit_quantity * (data.full_kg + data.weightp)
    total_crew = data.unit_quantity * data.crew_size

    scenario = Scenario(
        name=data.name,
        liters_per_100km=data.liters_per_100km,
        weightp=data.weightp,
        empty_kg=data.empty_kg,
        full_kg=data.full_kg,
        crew_size=data.crew_size,
        unit_quantity=data.unit_quantity,
        distance=data.distance,
        cargo_weight=data.cargo_weight,
        fuel_per_trip_l=round(fuel_per_trip, 2),
        payload_per_trip_kg=payload_per_trip,
        trips=trips,
        total_fuel_l=round(trips * fuel_per_trip, 2),
        convoy_weight_kg=convoy_weight,
        total_crew=total_crew,
    )
    db.add(scenario)
    db.commit()
    db.refresh(scenario)
    return scenario


@router.get("", response_model=list[ScenarioOut])
def list_scenarios(db: Session = Depends(get_db)):
    return db.query(Scenario).order_by(Scenario.created_at.desc()).all()


@router.get("/{scenario_id}", response_model=ScenarioOut)
def get_scenario(scenario_id: int, db: Session = Depends(get_db)):
    scenario = db.get(scenario, scenario_id)
    if not scenario:
        raise HTTPException(status_code=404, detail="Сценарий не найден")
    return scenario


@router.delete("/{scenario_id}", status_code=204)
def delete_scenario(scenario_id: int, db: Session = Depends(get_db)):
    scenario = db.get(scenario, scenario_id)
    if not scenario:
        raise HTTPException(status_code=404, detail="Сценарий не найден")
    db.delete(scenario)
    db.commit()