class Meal:
    def __init__(self, name: str):
        self.name = name
        self.foods = []

    def add_food(self, food):
        self.foods.append(food)

    # Write these out tomorrow
    def get_total_cals(self) -> int:
        total = 0
        for food in self.foods:
            total += food.food_calories
        return int(total)

    def get_total_protein(self) -> float:
        total_p = 0
        for food in self.foods:
            total_p += food.food_protein
        return float(total_p)

    def get_total_fats(self) -> float:
        total_f = 0
        for food in self.foods:
            total_f += food.food_fats
        return float(total_f)

    def get_total_carbs(self) -> float:
        total_c = 0
        for food in self.foods:
            total_c += food.food_carbs
        return float(total_c)

    def __str__(self):
        return (f"Meal example: {self.name}, number of foods inside the meal {len(self.foods)} with a total of "
                f"{self.get_total_cals()} calories")