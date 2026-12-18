"""Utility functions for the Recipe & Meal Planner."""

import json, random, csv


def load_config(filename):
    """Load application configuration from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def load_recipes(filename):
    """Load recipe data from a JSON file."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def search_by_name(recipes, search_term):
    """Return recipes whose names contain the search term."""
    search_term = search_term.lower()
    return [
        recipe
        for recipe in recipes
        if search_term in recipe["name"].lower()
    ]


def filter_by_category(recipes, category):
    """Return recipes that match the requested category."""
    category = category.lower()
    return [
        recipe
        for recipe in recipes
        if category in [tag.lower() for tag in recipe["category"]]
    ]


def favorite_recipe(recipes, recipe_number):
    """Add the Favorite category to a selected recipe."""
    if recipe_number < 1 or recipe_number > len(recipes):
        return False

    recipe = recipes[recipe_number - 1]

    if "Favorite" in recipe["category"]:
        return False

    recipe["category"].append("Favorite")
    return True

def random_meal_suggestion(recipes):
    """Return a randomly selected recipe"""
    if not recipes:
        return None

    return random.choice(recipes)

def generate_grocery_list(selected_recipes):
    """Generate a grocery list from selected recipes."""

    grocery_list = []

    for recipe in selected_recipes:
        for ingredient in recipe["ingredients"]:
            grocery_list.append(ingredient)

    return grocery_list

def save_grocery_list(grocery_list, choice, filename=None):
    """Save the grocery list in the selected file format."""

    if choice == "1":
        filename = filename or "grocery_list.txt"

        with open(filename, "w", encoding="utf-8") as file:
            for ingredient in grocery_list:
                file.write(
                    f"{ingredient['quantity']} "
                    f"{ingredient['unit']} "
                    f"{ingredient['name']}\n"
                )

    elif choice == "2":
        filename = filename or "grocery_list.csv"

        with open(filename, "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(
                file, fieldnames=["name", "quantity", "unit"]
            )
            writer.writeheader()
            writer.writerows(grocery_list)

    elif choice == "3":
        filename = filename or "grocery_list.json"

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(grocery_list, file, indent=4)

    else:
        return False

    return True