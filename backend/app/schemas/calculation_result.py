from pydantic import BaseModel, Field

#Расход топлива на один рейс (л)
class FuelCalcResult(BaseModel):
    per_trip_l: float = Field(..., ge=0)

#Суммарная полезная нагрузка колонны за один рейс (кг)
class PayloadResult(BaseModel):
    total_kg: float = Field(..., ge=0)

#Масса колонны в движении (кг)
class ConvoyWeightResult(BaseModel):
    total_kg: float = Field(..., ge=0)

#Суммарный экипаж колонны (чел)
class CrewResult(BaseModel):
    total: int = Field(..., ge=0)

# Итог расчёта тактической колонны
class ConvoyCalcResult(BaseModel):
    fuel: FuelCalcResult
    payload: PayloadResult
    convoy_weight: ConvoyWeightResult
    crew: CrewResult
    trips: int = Field(..., ge=0)
    total_fuel_l: float = Field(..., ge=0)