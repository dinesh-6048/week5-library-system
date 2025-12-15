# personal_info.py
# Personal Information Manager - Week 1 Project
# Author: Dinesh (replace with your full name)

# ==============================================
# WELCOME SECTION
# ==============================================
print("=" * 40)
print("    PERSONAL INFORMATION MANAGER")
print("=" * 40)
print()

# ==============================================
# STATIC INFORMATION (ALREADY KNOWN)
# ==============================================
# Your basic information (you can change these)
name = "Dinesh Naidu"      # string
age = 22                   # integer
city = "Bangalore"         # string
hobby = "learning Python"  # string

# Add comments so you remember:
# name    -> stores your full name
# age     -> stores your age in years
# city    -> stores the city you live in
# hobby   -> stores one hobby or interest

# ==============================================
# USER INPUT SECTION
# ==============================================
print("Please tell me about yourself:")
print("-" * 30)

# Ask for favorite food
favorite_food = input("What's your favorite food? ").strip()

# Basic validation: keep asking if empty
while favorite_food == "":
    print("Please enter a valid food (it cannot be empty).")
    favorite_food = input("What's your favorite food? ").strip()

# Ask for favorite color
favorite_color = input("What's your favorite color? ").strip()

while favorite_color == "":
    print("Please enter a valid color (it cannot be empty).")
    favorite_color = input("What's your favorite color? ").strip()

# Use string methods to format nicely
favorite_food = favorite_food.title()
favorite_color = favorite_color.title()

# ==============================================
# CALCULATIONS
# ==============================================
age_in_months = age * 12  # calculate age in months

# ==============================================
# OUTPUT SECTION
# ==============================================
print()
print("=" * 40)
print("        YOUR INFORMATION")
print("=" * 40)
print()

print(f"Name          : {name}")
print(f"Age           : {age} years ({age_in_months} months old)")
print(f"City          : {city}")
print(f"Hobby         : {hobby}")
print()
print(f"Favorite Food : {favorite_food}")
print(f"Favorite Color: {favorite_color}")
print()

print("=" * 40)
print("Thanks for using this program!")
print("=" * 40)
