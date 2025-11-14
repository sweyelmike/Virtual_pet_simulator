# Virtual Pet Simulator
# Created by: SWETHA M
# This program allows the user to interact with a virtual pet by feeding,
# playing, and checking its status. The pet's hunger and happiness levels
# change based on actions and time.

import time

# -----------------------------
# INITIAL PET SETUP
# -----------------------------
def create_pet():
    print("🐾 Welcome to the Virtual Pet Simulator!")
    pet_name = input("Enter your pet's name: ")
    pet = {
        "name": pet_name,
        "hunger": 50,     # 0 = not hungry, 100 = very hungry
        "happiness": 50   # 0 = sad, 100 = very happy
    }
    return pet


# -----------------------------
# FEED PET FUNCTION
# -----------------------------
def feed_pet(pet):
    print(f"\n🍖 Feeding {pet['name']}...")
    pet["hunger"] -= 20
    pet["happiness"] -= 5  # Slight decrease in happiness
    if pet["hunger"] < 0:
        pet["hunger"] = 0
    print("✔ Hunger decreased!")
    check_limits(pet)


# -----------------------------
# PLAY WITH PET FUNCTION
# -----------------------------
def play_with_pet(pet):
    print(f"\n🎮 Playing with {pet['name']}...")
    pet["happiness"] += 20
    pet["hunger"] += 10  # Playing makes it hungry
    if pet["happiness"] > 100:
        pet["happiness"] = 100
    print("✔ Happiness increased!")
    check_limits(pet)


# -----------------------------
# CHECK STATUS FUNCTION
# -----------------------------
def check_status(pet):
    print("\n📊 Pet Status")
    print(f"Name      : {pet['name']}")
    print(f"Hunger    : {pet['hunger']}/100")
    print(f"Happiness : {pet['happiness']}/100")

    if pet["hunger"] > 80:
        print("⚠ Your pet is very hungry and becoming sad!")
    if pet["happiness"] < 20:
        print("⚠ Your pet is feeling lonely and unhappy.")

    print("-------------------------------------------")


# -----------------------------
# LIMIT CHECK AND GAME OVER
# -----------------------------
def check_limits(pet):
    # Hunger too high → sadness
    if pet["hunger"] > 80:
        pet["happiness"] -= 10
        print("😢 Your pet is sad because it is too hungry!")

    # Game over conditions
    if pet["hunger"] >= 100:
        print("\n💀 GAME OVER: Your pet became too hungry!")
        exit()
    if pet["happiness"] <= 0:
        print("\n💀 GAME OVER: Your pet became too sad!")
        exit()


# -----------------------------
# AUTOMATIC CHANGES OVER TIME
# -----------------------------
def time_effects(pet):
    pet["hunger"] += 5
    pet["happiness"] -= 3

    if pet["hunger"] > 100:
        pet["hunger"] = 100
    if pet["happiness"] < 0:
        pet["happiness"] = 0

    check_limits(pet)


# -----------------------------
# MAIN GAME LOOP
# -----------------------------
def start_game():
    pet = create_pet()
    action_count = 0

    while True:
        print("\n========== MENU ==========")
        print("1. Feed Pet")
        print("2. Play With Pet")
        print("3. Check Status")
        print("4. Quit")
        print("==========================")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            feed_pet(pet)
        elif choice == "2":
            play_with_pet(pet)
        elif choice == "3":
            check_status(pet)
        elif choice == "4":
            print("\n👋 Exiting the game. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1–4.")

        # Track time — after every 2 actions, automatic change happens
        action_count += 1
        if action_count % 2 == 0:
            print("\n⏳ Time passes... your pet feels slightly different.")
            time_effects(pet)


# Start the game
start_game()
