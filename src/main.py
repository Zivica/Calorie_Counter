import PyQt6
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
import sys
from models.food import Food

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