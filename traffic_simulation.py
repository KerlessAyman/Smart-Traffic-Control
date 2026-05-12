import random
import matplotlib.pyplot as plt

time_steps = 30

# 4-Way Intersection Queues
north_queue = 0
south_queue = 0
east_queue = 0
west_queue = 0

# History for Graphs
ns_history = []
ew_history = []

# Adaptive Passing Function
def get_cars_to_pass(total_congestion):
    if total_congestion > 40:
        return 8
    elif total_congestion > 20:
        return 5
    else:
        return 3


for t in range(time_steps):

    # Random cars arrive every time step
    north_queue += random.randint(0, 5)
    south_queue += random.randint(0, 5)
    east_queue += random.randint(0, 5)
    west_queue += random.randint(0, 5)

    # Total congestion for each agent
    ns_total = north_queue + south_queue
    ew_total = east_queue + west_queue

    print(f"\nTime Step {t + 1}")
    print("-" * 50)

    print("Before Decision:")
    print(f"North Queue: {north_queue}")
    print(f"South Queue: {south_queue}")
    print(f"East Queue : {east_queue}")
    print(f"West Queue : {west_queue}")

    # Intelligent Decision Making

    if ns_total > ew_total:
        agent_a_action = "Extended Green"
        agent_b_action = "Red"

        cars_to_pass = get_cars_to_pass(ns_total)

        north_passed = min(north_queue, cars_to_pass)
        south_passed = min(south_queue, cars_to_pass)

        north_queue -= north_passed
        south_queue -= south_passed

    elif ew_total > ns_total:
        agent_a_action = "Red"
        agent_b_action = "Extended Green"

        cars_to_pass = get_cars_to_pass(ew_total)

        east_passed = min(east_queue, cars_to_pass)
        west_passed = min(west_queue, cars_to_pass)

        east_queue -= east_passed
        west_queue -= west_passed

    else:
        agent_a_action = "Green"
        agent_b_action = "Red"

        cars_to_pass = 2

        north_passed = min(north_queue, cars_to_pass)
        south_passed = min(south_queue, cars_to_pass)

        north_queue -= north_passed
        south_queue -= south_passed

    print(f"\nAgent A (North/South): {agent_a_action}")
    print(f"Agent B (East/West): {agent_b_action}")
    print(f"Cars Allowed to Pass per Active Road: {cars_to_pass}")

    print("\nAfter Decision:")
    print(f"North Queue: {north_queue}")
    print(f"South Queue: {south_queue}")
    print(f"East Queue : {east_queue}")
    print(f"West Queue : {west_queue}")

    # Save history
    ns_history.append(north_queue + south_queue)
    ew_history.append(east_queue + west_queue)

# Plot Results
plt.figure(figsize=(10, 5))

plt.plot(ns_history, label="North/South Congestion")
plt.plot(ew_history, label="East/West Congestion")

plt.xlabel("Time Step")
plt.ylabel("Cars Waiting")
plt.title("4-Way Adaptive Smart Traffic Control")

plt.legend()
plt.grid()

plt.show()