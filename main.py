print("🎥 Welcome! CatBot at your service with movie tips!")
print("Let CatBot quiz you a little so I can pick a pawsome film!")
print()

# Movie database
movies = {
    "action": [
        {"title": "Starlight", "rating": "⭐⭐⭐⭐", "about": "Dreamer robot story!"},
        {"title": "Speed Chase", "rating": "⭐⭐⭐⭐", "about": "High-speed car thrills!"},
        {"title": "Galactic Warriors", "rating": "⭐⭐⭐⭐⭐", "about": "Epic space battles!"}
    ],

    "comedy": [
        {"title": "Laugh Riot", "rating": "⭐⭐⭐⭐", "about": "Hilarious misadventures!"},
        {"title": "Funny Bones", "rating": "⭐⭐⭐⭐", "about": "Comedy of errors!"},
        {"title": "Joke's On You", "rating": "⭐⭐⭐⭐⭐", "about": "Stand-up comedy gold!"}
    ],

    "adventure": [
        {"title": "Shadow Quest", "rating": "⭐⭐⭐⭐", "about": "Mystery and magic!"},
        {"title": "Island Escape", "rating": "⭐⭐⭐⭐", "about": "Survival adventure!"},
        {"title": "Treasure Hunt", "rating": "⭐⭐⭐⭐⭐", "about": "Exciting treasure chase!"}
    ],

    "cartoon": [
        {"title": "Fluffy Land", "rating": "⭐⭐⭐⭐", "about": "Cute animal adventures!"},
        {"title": "Sky Buddies", "rating": "⭐⭐⭐⭐", "about": "Magical pet tales!"},
        {"title": "Mini Monsters", "rating": "⭐⭐⭐⭐⭐", "about": "Colorful animated fun!"}
    ]
}

# Step 1: Ask primary genre
print("🎬 Choose your favorite movie genre:")
print("1. Action")
print("2. Comedy")
print("3. Adventure")
print("4. Cartoon")

genre_choice = input("Enter the number of your choice (1–4): ")

if genre_choice == "1":
    genre = "action"
elif genre_choice == "2":
    genre = "comedy"
elif genre_choice == "3":
    genre = "adventure"
elif genre_choice == "4":
    genre = "cartoon"
else:
    genre = "cartoon"
    print("I didn't understand that, so I'll pick Cartoon for you!")

print("\nGreat choice! Now, let's narrow it down a bit more.")
print("a. Animals")
print("b. Superheroes")
print("c. Funny characters")
print("d. Magic")

like_choice = input("Enter your choice (a–d): ")

# Bonus preference
if like_choice == "a":
    bonus_preference = "animals"
elif like_choice == "b":
    bonus_preference = "superheroes"
elif like_choice == "c":
    bonus_preference = "funny characters"
elif like_choice == "d":
    bonus_preference = "magic"
else:
    bonus_preference = "magic"

print("\n⭐ CatBot is thinking... ⭐\n")

# Step 3: Show recommendations
print("Here are some movie recommendations for you:\n")

for m in movies[genre]:
    print(f"Movie: {m['title']}")
    print(f"Rating: {m['rating']}")
    print(f"About: {m['about']}")
    print("➖" * 30)

# Step 4: Extra surprise
print("\n🎉 Surprise Movie Pick! 🎉")
print("CatBot's secret choice for you: 🌟 Mini Monsters 🌟")

print("\nThanks for using CatBot! Enjoy your movie time! 🍿😺")