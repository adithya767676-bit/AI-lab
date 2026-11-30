
import random
import math

N = 8

def cost(state):
    conflicts = 0

    for i in range(N):
        for j in range(i + 1, N):
            if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
                conflicts += 1

    return conflicts


def get_neighbor(state):
    new_state = state.copy()

    col = random.randint(0, N - 1)
    row = random.randint(0, N - 1)

    while row == new_state[col]:
        row = random.randint(0, N - 1)

    new_state[col] = row

    return new_state


def simulated_annealing():
    current = [random.randint(0, N - 1) for _ in range(N)]

    T = 100
    cooling_rate = 0.99

    while T > 0.001:
        next_state = get_neighbor(current)

        delta_E = cost(current) - cost(next_state)

        if delta_E > 0:
            current = next_state

        else:
            probability = math.exp(delta_E / T)

            if random.random() < probability:
                current = next_state

        if cost(current) == 0:
            return current

        T = T * cooling_rate

    return current


def print_board(state):
    for row in range(N):
        for col in range(N):
            if state[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


solution = None

for i in range(100):
    result = simulated_annealing()

    if cost(result) == 0:
        solution = result
        break

if solution is not None:
    print("Solution Found:")
    print_board(solution)
    print("Number of conflicts:", cost(solution))
else:
    print("Solution not found!")
