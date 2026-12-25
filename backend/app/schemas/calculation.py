from pydantic import BaseModel, Field, PositiveFloat, PositiveInt

#расход топлива на 100 км (1 л / 100 км)
class FuelCalc(BaseModel):
    liters_per_100km: PositiveFloat = Field(..., gt = 0, le = 200)

#полезная нагрузка 1-й машины (кг)
class PayloadWeightKg(BaseModel):
    weightp: PositiveFloat = Field(..., gt = 0)

#вес одной пустой и одной полной машин
class UnitWeightKg(BaseModel):
    empty_kg: PositiveFloat = Field(..., gt = 0)
    full_kg: PositiveFloat = Field(..., gt = 0)

#численность экипажа (чел)
class CrewSize(BaseModel):
    crew_size: PositiveInt = Field(..., ge = 1, le = 20)

#численность машин (ед)
class UnitsCount(BaseModel):
    unit_quantity: PositiveInt = Field(..., ge=1)

#дистанция маршрута (км)
class DistanceKm(BaseModel):
    distance: PositiveFloat = Field(..., gt=0)

#масса перевозимого груза (кг)
class CargoMassKg(BaseModel):
    cargo_weight: PositiveFloat = Field(..., gt=0)

#полный расчёт по всем параметрам
class ConvoyInput(BaseModel):
    fuel: FuelCalc
    payload: PayloadWeightKg
    unit_weight: UnitWeightKg
    crew: CrewSize
    units: UnitsCount
    distance_km: DistanceKm
    cargo_mass_kg: CargoMassKg