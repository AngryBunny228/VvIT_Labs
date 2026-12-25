from models.vehicle import Vehicle


class Truck(Vehicle):
    def __init__(self, brand: str, model: str, year: int, max_load: float):
        super().__init__(brand, model, year)
        self.max_load = max_load

    def get_info(self) -> str:
        return f"{super().get_info()}, грузоподъемность: {self.max_load} т"

    def move(self, distance: float) -> str:
        base = super().move(distance)
        return f"Грузовик перевозит {self.max_load} т груза -> {base}"