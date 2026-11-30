
import random

N = 4

def heuristic(state):
    conflicts = 0

    for i in range(N):
        for j in range(i + 1, N):
            if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1

    return conflicts


def get_neighbors(state):
    neighbors = []

    for col in range(N):
        for row in range(N):
            if row != state[col]:
                new_state = list(state)
                new_state[col] = row
                neighbors.append(new_state)

    return neighbors


def hill_climbing():
    current = [random.randint(0, N - 1) for _ in range(N)]

    while True:
        neighbors = get_neighbors(current)

        neighbor = min(neighbors, key=heuristic)

        if heuristic(neighbor) >= heuristic(current):
            return current

        current = neighbor


def print_board(state):
    for row in range(N):
        for col in range(N):
            if state[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


solution = hill_climbing()

print("Final State:")
print_board(solution)

print("Number of conflicts:", heuristic(solution))

if heuristic(solution) == 0:
    print("Solution Found!")
else:
    print("Local Minimum Reached. No Solution Found.")
