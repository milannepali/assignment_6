
#1
import random
def rand_dice():
    return random.randint(1, 6)
while True:
    res = rand_dice()
    print(f"rolled {res} times")
    if res == 6:
        break


#2
import random

def roll_dice(sides):
    return random.randint(1, sides)
max_side = int(input("Enter the number of sides on the dice: "))
while True:
    result = roll_dice(max_side)
    print("Rolled:", result)
    if result == max_side:
        break

#3
def gallons_to_liters(gallons):
    return gallons * 3.78541  # 1 gallon = 3.78541 liters
while True:
    gallons = float(input("Enter volume in gallons (negative to stop): "))
    if gallons < 0:
        break
    liters = gallons_to_liters(gallons)
    print(f"{gallons} gallons = {liters:.2f} liters")

#4
def sum_list(numbers):
    return sum(numbers)
my_list = [2, 5, 7, 10]
total = sum_list(my_list)
print("Sum of list:", total)

#5
def remove_odd(numbers):
    return [num for num in numbers if num % 2 == 0]
original_list = [1, 2, 3, 4, 5, 6]
new_list = remove_odd(original_list)
print("Original list:", original_list)
print("Even numbers only:", new_list)


#6
import math

def pizza_unit_price(diameter_cm, price_eur):
    radius_m = (diameter_cm / 100) / 2
    area_m2 = math.pi * radius_m ** 2
    return price_eur / area_m2
diameter1 = float(input("Enter diameter of pizza 1 (cm): "))
price1 = float(input("Enter price of pizza 1 (€): "))
diameter2 = float(input("Enter diameter of pizza 2 (cm): "))
price2 = float(input("Enter price of pizza 2 (€): "))
unit_price1 = pizza_unit_price(diameter1, price1)
unit_price2 = pizza_unit_price(diameter2, price2)
print(f"Pizza 1 unit price: €{unit_price1:.2f}/m²")
print(f"Pizza 2 unit price: €{unit_price2:.2f}/m²")
if unit_price1 < unit_price2:
    print("Pizza 1 is better value for money.")
else:
    print("Pizza 2 is better value for money.")



