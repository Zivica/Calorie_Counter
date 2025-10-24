from models.food import Food
from models.meal import Meal
from models.user import User

# Create some foods
apple = Food(
    food_name="Apple",
    food_price=50,
    food_calories=95,
    food_protein=0.5,
    food_fats=0.3,
    food_carbs=25.0,
    food_vitamin="Vitamin C"
)

chicken = Food(
    food_name="Grilled Chicken Breast",
    food_price=300,
    food_calories=165,
    food_protein=31.0,
    food_fats=3.6,
    food_carbs=0.0,
    food_vitamin="Vitamin B6"
)

# Create a meal and add foods
lunch = Meal("Lunch")
lunch.add_food(apple)
lunch.add_food(chicken)

# Test the meal
print(lunch)
print(f"Total protein: {lunch.get_total_protein()}g")
print(f"Total fats: {lunch.get_total_fats()}g")
print(f"Total carbs: {lunch.get_total_carbs()}g")