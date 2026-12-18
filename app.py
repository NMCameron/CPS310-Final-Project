"""CPS 310 Recipe & Meal Planner starter application."""

from recipe_utils import filter_by_category, load_config, load_recipes, search_by_name, favorite_recipe, random_meal_suggestion, generate_grocery_list, save_grocery_list

def display_recipe(recipe):
    """Display one recipe in a readable format."""
    print(f"\n{recipe['name']}")
    print("-" * len(recipe["name"]))
    print(f"Category: {', '.join(recipe['category'])}")
    print(f"Servings: {recipe['servings']}")
    print(f"Prep time: {recipe['prep_time']} minutes")
    print(f"Cook time: {recipe['cook_time']} minutes")
    print("Ingredients:")
    for ingredient in recipe["ingredients"]:
        print(f"- {ingredient['quantity']} {ingredient['unit']} {ingredient['name']}")


def list_recipes(recipes):
    """Display a numbered list of recipe names."""
    if not recipes:
        print("\nNo recipes found.")
        return

    print("\nRecipes")
    print("-------")
    for index, recipe in enumerate(recipes, start=1):
        print(f"{index}. {recipe['name']} ({', '.join(recipe['category'])})")


def choose_recipe(recipes):
    """Prompt the user to select and view a recipe."""
    list_recipes(recipes)
    if not recipes:
        return

    try:
        selection = int(input("\nEnter recipe number: "))
    except ValueError:
        print("Invalid selection.")
        return

    if selection < 1 or selection > len(recipes):
        print("Invalid selection.")
        return

    display_recipe(recipes[selection - 1])

def choose_favorite(recipes):
    """Prompt the user to favorite a recipe."""
    list_recipes(recipes)

    if not recipes:
        return

    try:
        selection = int(input("\nEnter recipe number: "))
    except ValueError:
        print("Invalid selection.")
        return

    if favorite_recipe(recipes, selection):
        print("Recipe added to favorites.")
    else:
        print("Invalid selection or recipe already favorited.")
def suggest_meal(recipes):
    """Display a randomly selected recipe."""
    recipe = random_meal_suggestion(recipes)

    if recipe is None:
        print("No recipes available.")
        return

    display_recipe(recipe)



def export_grocery_list(grocery_list):
    """Prompt the user to select an export format."""

    print("\nExport Grocery List")
    print("1.) Text file (.txt)")
    print("2.) CSV file (.csv)")
    print("3.) JSON file (.json)")

    choice = input("Choose an option: ").strip()

    if save_grocery_list(grocery_list, choice):
        print("Grocery list saved successfully.")
    else:
        print("Invalid option. Please choose 1-3.")

def choose_grocery_list(recipes):
    """Prompt the user to select recipes for a grocery list."""

    list_recipes(recipes)

    if not recipes:
        return

    selections = input("Enter recipe numbers separated by commas: ")

    try:
        numbers = [int(num) for num in selections.split(",")]
    except ValueError:
        print("Invalid selection.")
        return

    if any(num < 1 or num > len(recipes) for num in numbers):
        print("Invalid recipe selection.")
        return

    selected_recipes = [recipes[num - 1] for num in numbers]

    grocery_list = generate_grocery_list(selected_recipes)

    export_grocery_list(grocery_list)


def main():
    """Run the starter Recipe & Meal Planner."""
    config = load_config("config.json")
    recipes = load_recipes(config["recipe_file"])

    while True:
        print(f"\n{config['app_title']}")
        print("=" * len(config["app_title"]))
        print("1. List all recipes")
        print("2. Search recipes by name")
        print("3. Filter recipes by category")
        print("4. View recipe details")
        print("5. Add recipe to favorites")
        print("6. View favorites")
        print("7. Random meal suggestion")
        print("8. Generate grocery list")
        print("9. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            list_recipes(recipes)
        elif choice == "2":
            term = input("Enter recipe name: ").strip()
            list_recipes(search_by_name(recipes, term))
        elif choice == "3":
            category = input("Enter category: ").strip()
            list_recipes(filter_by_category(recipes, category))
        elif choice == "4":
            choose_recipe(recipes)
        elif choice == "5":
            choose_favorite(recipes)
        elif choice == "6":
            list_recipes(filter_by_category(recipes, "Favorite"))
        elif choice == "7":
            suggest_meal(recipes)
        elif choice == "8":
            choose_grocery_list(recipes)
        elif choice == "9":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-7.")


if __name__ == "__main__":
    main()