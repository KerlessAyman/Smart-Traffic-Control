import numpy as np

# Strategies for each traffic light agent
strategies = ["Green", "Red", "Extended Green"]

# Payoff matrix

payoff_matrix = {
    ("Green", "Green"): (-10, -10),        
    ("Green", "Red"): (8, 2),              
    ("Green", "Extended Green"): (-5, 5),   

    ("Red", "Green"): (2, 8),               
    ("Red", "Red"): (-3, -3),             
    ("Red", "Extended Green"): (1, 9),      

    ("Extended Green", "Green"): (5, -5),   
    ("Extended Green", "Red"): (9, 1),      
    ("Extended Green", "Extended Green"): (-8, -8)  
}


def print_payoff_matrix():
    print("\nPayoff Matrix:")
    print("-" * 50)

    for a in strategies:
        for b in strategies:
            print(f"Agent A: {a:15} | Agent B: {b:15} -> Payoff: {payoff_matrix[(a, b)]}")


def best_response_to_b(agent, b_strategy):
    best_strategy = None
    best_payoff = -999

    for a_strategy in strategies:
        payoff_a = payoff_matrix[(a_strategy, b_strategy)][0]

        if payoff_a > best_payoff:
            best_payoff = payoff_a
            best_strategy = a_strategy

    return best_strategy, best_payoff


def best_response_to_a(agent, a_strategy):
    best_strategy = None
    best_payoff = -999

    for b_strategy in strategies:
        payoff_b = payoff_matrix[(a_strategy, b_strategy)][1]

        if payoff_b > best_payoff:
            best_payoff = payoff_b
            best_strategy = b_strategy

    return best_strategy, best_payoff


def find_nash_equilibrium():
    nash_equilibria = []

    for a_strategy in strategies:
        for b_strategy in strategies:
            best_a, _ = best_response_to_b("A", b_strategy)
            best_b, _ = best_response_to_a("B", a_strategy)

            if a_strategy == best_a and b_strategy == best_b:
                nash_equilibria.append((a_strategy, b_strategy))

    return nash_equilibria

def dominated_strategies():
    print("\nDominated Strategies Analysis:")
    print("-" * 50)

    print("Strategy 'Green' can be risky when the other agent also chooses Green.")
    print("Strategy 'Red' is weak when the road has high congestion.")
    print("Strategy 'Extended Green' is useful when the road is crowded,")
    print("but dangerous if both agents choose it at the same time.")

    print("\nConclusion:")
    print("Unsafe combinations such as (Green, Green) and")
    print("(Extended Green, Extended Green) should be avoided.")


def mixed_strategy_decision(road_a_queue, road_b_queue):
    total = road_a_queue + road_b_queue

    if total == 0:
        return "Green", "Red"

    probability_a = road_a_queue / total
    probability_b = road_b_queue / total

    print("\nMixed Strategy Probabilities:")
    print("-" * 50)
    print(f"Probability of giving priority to Road A: {probability_a:.2f}")
    print(f"Probability of giving priority to Road B: {probability_b:.2f}")

    if probability_a > probability_b:
        return "Extended Green", "Red"
    elif probability_b > probability_a:
        return "Red", "Extended Green"
    else:
        return "Green", "Red"


def test_mixed_strategy():
    print("\nMixed Strategy Example:")
    print("-" * 50)

    road_a_queue = 8
    road_b_queue = 2

    action_a, action_b = mixed_strategy_decision(road_a_queue, road_b_queue)

    print(f"Road A Queue = {road_a_queue}")
    print(f"Road B Queue = {road_b_queue}")
    print(f"Agent A Action = {action_a}")
    print(f"Agent B Action = {action_b}")


if __name__ == "__main__":
    print_payoff_matrix()

    print("\nBest Responses:")
    print("-" * 50)

    for b in strategies:
        best_a, payoff = best_response_to_b("A", b)
        print(f"If Agent B chooses {b}, Agent A best response is {best_a} with payoff {payoff}")

    for a in strategies:
        best_b, payoff = best_response_to_a("B", a)
        print(f"If Agent A chooses {a}, Agent B best response is {best_b} with payoff {payoff}")

    print("\nPure Nash Equilibrium:")
    print("-" * 50)

    equilibria = find_nash_equilibrium()

    if equilibria:
        for eq in equilibria:
            print(f"Nash Equilibrium found: Agent A = {eq[0]}, Agent B = {eq[1]}")
    else:
        print("No pure Nash Equilibrium found.")

    dominated_strategies()
    test_mixed_strategy()
        
        