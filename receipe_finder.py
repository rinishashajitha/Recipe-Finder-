import sqlite3

# Connect to SQLite database (auto creates if not exists)
conn = sqlite3.connect("recipes.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS recipes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE,
    ingredients TEXT,
    preparation TEXT
)
""")
conn.commit()

# Preload recipes (only if empty)
cursor.execute("SELECT COUNT(*) FROM recipes")
if cursor.fetchone()[0] == 0:
    recipes_data = [
        ("Dosa", 
         "Rice, Urad dal, Fenugreek seeds, Salt, Oil",
         "1. Soak rice, urad dal, and fenugreek seeds for 6 hours.\n"
         "2. Grind to a smooth batter and ferment overnight.\n"
         "3. Add salt and mix well.\n"
         "4. Heat a tawa, spread batter thinly, drizzle oil.\n"
         "5. Cook until golden brown and serve with chutney."),
        
        ("Idli", 
         "Rice, Urad dal, Fenugreek seeds, Salt",
         "1. Soak rice, urad dal, and fenugreek seeds for 6 hours.\n"
         "2. Grind to smooth batter, ferment overnight.\n"
         "3. Add salt, mix well.\n"
         "4. Pour batter into idli moulds and steam for 10-12 mins.\n"
         "5. Serve hot with sambar and chutney."),
        
        ("Paneer Butter Masala", 
         "Paneer, Butter, Tomatoes, Cream, Onion, Spices",
         "1. Heat butter, sauté onions till golden.\n"
         "2. Add tomato puree and cook till oil separates.\n"
         "3. Add spices, cream, and paneer cubes.\n"
         "4. Simmer for 5 minutes and serve with naan or rice."),
        
        ("Upma", 
         "Rava (semolina), Onion, Green chili, Curry leaves, Ghee, Spices",
         "1. Roast rava in ghee till aromatic.\n"
         "2. In another pan, heat ghee, add onions, green chili, curry leaves.\n"
         "3. Add water and salt, bring to boil.\n"
         "4. Slowly add rava, stirring constantly.\n"
         "5. Cook till fluffy and serve hot."),
        
        ("Masala Chai", 
         "Tea leaves, Milk, Water, Sugar, Ginger, Cardamom",
         "1. Boil water with ginger and cardamom.\n"
         "2. Add tea leaves and simmer for 2 minutes.\n"
         "3. Add milk and sugar, boil again.\n"
         "4. Strain into cups and serve hot."),
        
        ("Pongal", 
         "Rice, Moong dal, Ghee, Black pepper, Cumin, Cashews",
         "1. Dry roast moong dal for 2 minutes.\n"
         "2. Cook rice and dal together till soft.\n"
         "3. Heat ghee, add pepper, cumin, cashews.\n"
         "4. Pour into rice-dal mix, stir well.\n"
         "5. Serve hot with chutney or sambar.")
    ]
    cursor.executemany("INSERT INTO recipes (name, ingredients, preparation) VALUES (?, ?, ?)", recipes_data)
    conn.commit()

# Function to find recipe
def find_recipe(dish_name):
    cursor.execute("SELECT ingredients, preparation FROM recipes WHERE LOWER(name) = LOWER(?)", (dish_name,))
    result = cursor.fetchone()
    if result:
        print(f"\n🍴 Recipe for {dish_name.capitalize()}:\n")
        print(f"🛒 Ingredients: {result[0]}\n")
        print("👩‍🍳 Preparation Steps:")
        print(result[1])
    else:
        print(f"❌ Recipe for '{dish_name}' not found.")

# Main loop
while True:
    print("\n=== RECIPE FINDER ===")
    print("1. Find a Recipe")
    print("2. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == "1":
        dish = input("Enter dish name: ")
        find_recipe(dish)
    elif choice == "2":
        print("👋 Goodbye! Happy Cooking!")
        break
    else:
        print("❌ Invalid choice. Try again.")

conn.close()
