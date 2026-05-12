import os
import sys

# Menu options and corresponding files
menu_options = {
    "1": ("Game Theory Model", "game_theory.py"),
    "2": ("Traffic Simulation", "traffic_simulation.py"),
    "3": ("Performance Analysis", "analysis.py"),
    "4": ("Exit Program", None)
}


def display_menu():
    print("\n" + "=" * 65)
    print(" SMART TRAFFIC MANAGEMENT SYSTEM ")
    print("=" * 65)

    for key, value in menu_options.items():
        print(f"{key}. {value[0]}")

    print("=" * 65)


def execute_choice(choice):
    if choice not in menu_options:
        print("Invalid option! Please select again.")
        return True

    title, filename = menu_options[choice]

    if choice == "4":
        print("System Closed Successfully.")
        return False

    print(f"\nOpening: {title}")
    print("-" * 65)

    os.system(f'"{sys.executable}" {filename}')

    return True


# Main Loop
running = True

while running:
    display_menu()

    user_choice = input("Select an option: ")

    running = execute_choice(user_choice)