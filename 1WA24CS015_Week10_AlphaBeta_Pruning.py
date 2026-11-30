import math

def alpha_beta_search(state):
    """
    Returns the best action using Alpha-Beta pruning.
    """
    v = max_value(state, -math.inf, math.inf)

    # Return the action with the highest value
    for action in actions(state):
        if min_value(result(state, action), -math.inf, math.inf) == v:
            return action


def max_value(state, alpha, beta):
    """
    MAX player tries to maximize the utility value.
    """
    if terminal_test(state):
        return utility(state)

    v = -math.inf

    for action in actions(state):
        v = max(
            v,
            min_value(result(state, action), alpha, beta)
        )

        if v >= beta:
            return v

        alpha = max(alpha, v)

    return v


def min_value(state, alpha, beta):
    """
    MIN player tries to minimize the utility value.
    """
    if terminal_test(state):
        return utility(state)

    v = math.inf

    for action in actions(state):
        v = min(
            v,
            max_value(result(state, action), alpha, beta)
        )

        if v <= alpha:
            return v

        beta = min(beta, v)

    return v

# ---------------- Sample game tree ----------------
# MAX at the root, MIN at the next level, numbers are leaf utilities.
tree = {
    'A': ['B', 'C', 'D'],
    'B': [3, 12, 8],
    'C': [2, 4, 6],
    'D': [14, 5, 2]
}


def terminal_test(state):
    return isinstance(state, int)


def utility(state):
    return state


def actions(state):
    return range(len(tree[state]))


def result(state, action):
    return tree[state][action]


best = alpha_beta_search('A')
print("Game tree:", tree)
print("Best move for MAX from root A:", tree['A'][best])
print("Minimax value of root:", max_value('A', -math.inf, math.inf))
