import PyQt6
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
import sys
from models.food import Food
from models.user import User

user = User(
    username="mihajlo",
    password="secure123",
    name="Mihajlo",
    age=25,
    gender="male",
    height=180.0,
    current_weight=75.0,
    goal_weight=70.0,
    activity="moderately"
)

print(f"\n=== User: {user.name} ===")
print(f"Maintenance calories: {user.maintain}")
print(f"Weight loss calories: {user.lose}")
print(f"Weight gain calories: {user.gain}")


# Create a test food item
apple = Food(
    food_name="Apple",
    food_price=50,
    food_calories=95,
    food_protein=0.5,
    food_fats=0.3,
    food_carbs=25.0,
    food_vitamin="Vitamin C"
)

print(apple)