import random
import matplotlib.pyplot as plt
import numpy as np

time_steps = 50

road_a_queue = 0
road_b_queue = 0

road_a_history = []
road_b_history = []

total_waiting_a = 0
total_waiting_b = 0

for t in range(time_steps):

    # Cars arrive randomly
    road_a_queue += random.randint(0, 5)
    road_b_queue += random.randint(0, 5)

    before_a = road_a_queue
    before_b = road_b_queue

    # Intelligent decision making
    if before_a > before_b:

        action_a = "Extended Green"
        action_b = "Red"

        cars_passed = min(road_a_queue, 4)
        road_a_queue -= cars_passed

    elif before_b > before_a:

        action_a = "Red"
        action_b = "Extended Green"

        cars_passed = min(road_b_queue, 4)
        road_b_queue -= cars_passed

    else:

        action_a = "Green"
        action_b = "Red"

        cars_passed = min(road_a_queue, 3)
        road_a_queue -= cars_passed

    # Store queue history
    road_a_history.append(road_a_queue)
    road_b_history.append(road_b_queue)

    # Waiting statistics
    total_waiting_a += road_a_queue
    total_waiting_b += road_b_queue

# Calculate averages
average_wait_a = total_waiting_a / time_steps
average_wait_b = total_waiting_b / time_steps

print("\n===== PERFORMANCE ANALYSIS =====")
print(f"Average Waiting Cars in Road A: {average_wait_a:.2f}")
print(f"Average Waiting Cars in Road B: {average_wait_b:.2f}")

# Plot queue lengths
plt.figure(figsize=(10, 5))

plt.plot(road_a_history, label="Road A Queue")
plt.plot(road_b_history, label="Road B Queue")

plt.xlabel("Time Step")
plt.ylabel("Cars Waiting")
plt.title("Traffic Congestion Analysis")

plt.legend()
plt.grid()

plt.show()

# Bar chart for average waiting
plt.figure(figsize=(6, 5))

roads = ["Road A", "Road B"]
averages = [average_wait_a, average_wait_b]

plt.bar(roads, averages)

plt.ylabel("Average Waiting Cars")
plt.title("Average Waiting Comparison")

plt.show()