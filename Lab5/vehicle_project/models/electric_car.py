from models.vehicle import Vehicle


class ElectricCar(Vehicle):
    def __init__(self, brand: str, model: str, year: int, battery: float, range_km: float):
        super().__init__(brand, model, year)
        self.battery = float(battery)
        self.range_km = float(range_km)

    def get_info(self) -> str:
        return f"{super().get_info()}, батарея: {self.battery} кВт·ч, запас хода: {self.range_km} км"

    def move(self, distance: float) -> str:
        if distance > self.range_km:
            return f"Электромобиль не может проехать {distance} км: запас хода {self.range_km} км"
        base = super().move(distance)
        return f"Электромобиль едет на батарее ({self.battery} кВт·ч) -> {base}"