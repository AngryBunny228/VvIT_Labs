from models.vehicle import Vehicle


class Motorcycle(Vehicle):
    def __init__(self, brand: str, model: str, year: int, has_sidecar: bool):
        super().__init__(brand, model, year)
        self.has_sidecar = has_sidecar

    def get_info(self) -> str:
        sidecar = "да" if self.has_sidecar else "нет"
        return f"{super().get_info()}, коляска: {sidecar}"

    def move(self, distance: float) -> str:
        base = super().move(distance)
        return f"Мотоцикл едет по трассе -> {base}"