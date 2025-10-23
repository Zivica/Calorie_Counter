class Food:
    def __init__(self, food_name:str, food_price:int, food_calories:int,
                 food_protein:float, food_fats:float, food_carbs:float, food_vitamin:str):
        self.food_name = food_name
        self.food_price = food_price
        self.food_calories = food_calories
        self.food_protein = food_protein
        self.food_fats = food_fats
        self.food_carbs = food_carbs
        self.food_vitamin = food_vitamin

    # Method for parsing an f string so we can clearly exactly the 'specs' of each food item
    def __str__(self):
        return (f"{self.food_name}: {self.food_price} RSD, {self.food_calories} calories, {self.food_protein}"
                f" grams of protein, {self.food_fats} grams of fats, {self.food_carbs} gram of carbs, Sufficient in: {self.food_vitamin}")