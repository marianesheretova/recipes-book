recipes = {}

file = open("recipes.txt", "r", encoding="utf-8")

for line in file:
    line = line.strip()
    parts = line.split(":")
    recipe_name = parts[0]
    ingredients = parts[1].split(",")
    clean_ingredients = []

    for item in ingredients:
        clean_ingredients.append(item.strip())
    recipes[recipe_name] = clean_ingredients

file.close()

print("=== КНИГА РЕЦЕПТОВ ===")

user_products = input("Введите продукты (через запятую): ").lower()
products = user_products.split(", ")
found = False
for recipe, ingredients in recipes.items():
    if all(item in products for item in ingredients):
        print("Можно приготовить:", recipe)
        found = True

if found == False:
    print("Подходящих рецептов нет")

