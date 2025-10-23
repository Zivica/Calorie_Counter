class Meal:
    def __init__(self, name: str):
        self.name = name
        self.foods = []

    def add_food(self, food):
        self.foods.append(food)

    # Write these out tomorrow
    def get_total_cals(self) -> float:
        pass

    def get_total_protein(self) -> float:
        pass

    def get_total_fats(self) -> float:
        pass

    def get_total_carbs(self) -> float:
        pass