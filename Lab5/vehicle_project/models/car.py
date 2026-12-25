from models.vehicle import Vehicle


class Car(Vehicle):
    def __init__(self, brand: str, model: str, year: int, doors: int):
        super().__init__(brand, model, year)
        self.doors = doors

    def get_info(self) -> str:
        return f"{super().get_info()}, дверей: {self.doors}"

    def move(self, distance: float) -> str:
        base = super().move(distance)
        return f"Автомобиль едет по трассе -> {base}"