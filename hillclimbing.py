import random

def heuristic(state):
    n = len(state)
    conflicts = 0
    for i in range(n):
        for j in range(i+1, n):
            if state[i] == state[j] or abs(state[i]-state[j]) == abs(i-j):
                conflicts += 1
    return conflicts

def random_state(n):
    return [random.randrange(n) for _ in range(n)]

def best_neighbor(state):
    n = len(state)
    current_h = heuristic(state)
    best_h = current_h
    best_states = []
    for r in range(n):
        orig = state[r]
        for c in range(n):
            if c == orig: 
                continue
            state[r] = c
            h = heuristic(state)
            if h < best_h:
                best_h = h
                best_states = [state.copy()]
            elif h == best_h:
                best_states.append(state.copy())
        state[r] = orig
    return best_h, best_states

def hill_climb_once(n, max_sideways=100, allow_sideways=True):
    state = random_state(n)
    sideways = 0
    steps = 0
    while True:
        h = heuristic(state)
        if h == 0:
            return state, steps
        best_h, best_states = best_neighbor(state)
        if best_h < h:
            state = random.choice(best_states)
            steps += 1
            sideways = 0
            continue
        if allow_sideways and best_h == h and sideways < max_sideways and best_states:
            state = random.choice(best_states)
            steps += 1
            sideways += 1
            continue
        return None, steps

def random_restart_hill_climb(n=8, max_restarts=1000, **kwargs):
    for attempt in range(1, max_restarts+1):
        sol, steps = hill_climb_once(n, **kwargs)
        if sol is not None:
            return {"solution": sol, "attempts": attempt, "steps": steps}
    return {"solution": None, "attempts": max_restarts, "steps": None}

def print_board(state):
    n = len(state)
    for r in range(n):
        row = ['Q' if c == state[r] else '.' for c in range(n)]
        print(' '.join(row))
    print()

if __name__ == "__main__":
    random.seed()  # remove argument for different runs each time
    result = random_restart_hill_climb(8, max_restarts=500, max_sideways=200, allow_sideways=True)
    if result["solution"]:
        print(f"Solved in {result['attempts']} restart(s), {result['steps']} steps")
        print_board(result["solution"])
        print("State (row->col):", result["solution"])
    else:
        print("No solution found after", result["attempts"], "restarts")
