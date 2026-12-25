from ..schemas.calculation import ConvoyInput
from ..schemas.calculation_result import (
    ConvoyCalcResult,
    FuelCalcResult,
    PayloadResult,
    ConvoyWeightResult,
    CrewResult,
)
from math import ceil


def compute_convoy(data: ConvoyInput) -> ConvoyCalcResult:
    # Топливо на один рейс (туда-обратно)
    trip_km = data.distance_km.distance * 2
    fuel_per_trip = trip_km / 100 * data.fuel.liters_per_100km

    # Полезная нагрузка колонны за один рейс
    payload_per_trip = data.units.unit_quantity * data.payload.weightp

    # Число рейсов для перевозки всего груза
    trips = ceil(data.cargo_mass_kg.cargo_weight / payload_per_trip)

    # Масса колонны в движении (снаряжённые машины + груз)
    convoy_weight = data.units.unit_quantity * (data.unit_weight.full_kg + data.payload.weightp)

    # Суммарный экипаж
    total_crew = data.units.unit_quantity * data.crew.crew_size

    return ConvoyCalcResult(
        fuel=FuelCalcResult(per_trip_l=round(fuel_per_trip, 2)),
        payload=PayloadResult(total_kg=payload_per_trip),
        convoy_weight=ConvoyWeightResult(total_kg=convoy_weight),
        crew=CrewResult(total=total_crew),
        trips=trips,
        total_fuel_l=round(trips * fuel_per_trip, 2),
    )