"""Water sort solver, used to measure how hard a level is."""
from collections import Counter, deque


def validate(level, capacity):
    for bottle in level:
        if len(bottle) > capacity:
            raise ValueError(f"Bottle {bottle} holds more than {capacity} layers")
    counts = Counter()
    for bottle in level:
        counts.update(bottle)
    problems = []
    for colour, count in counts.items():
        if count != capacity:
            problems.append(f"Colour {colour!r} appears {count} times, expected {capacity}")
    if problems:
        raise ValueError("; ".join(problems))


def canonical(bottles):
    bottles = [tuple(bottle) for bottle in bottles]
    return tuple(sorted(bottles))


def is_solved(state, capacity):
    for bottle in state:
        if bottle and (len(bottle) != capacity or len(set(bottle)) != 1):
            return False
    return True


def top_run(bottle):
    colour = bottle[-1]
    run = 0
    for layer in reversed(bottle):
        if layer != colour:
            break
        run += 1
    return colour, run


def next_states(state, capacity):
    states = []
    for i, source in enumerate(state):
        if not source:
            continue
        colour, run = top_run(source)
        for j, target in enumerate(state):
            if i == j or len(target) == capacity:
                continue
            if target and target[-1] != colour:
                continue
            if not target and run == len(source):
                continue
            amount = min(run, capacity - len(target))
            bottles = list(state)
            bottles[i] = source[:-amount]
            bottles[j] = target + (colour,) * amount
            states.append(canonical(bottles))
    return states


def analyse(level, capacity=4, max_states=1_000_000):
    validate(level, capacity)
    free_slots = 0
    for bottle in level:
        free_slots += capacity - len(bottle)

    # Forward BFS
    start = canonical(level)
    distance = {start: 0}
    parents = {start: []}  
    solved_states = []
    min_pours = None
    queue = deque([start])
    while queue:
        state = queue.popleft()
        if is_solved(state, capacity):
            solved_states.append(state)
            if min_pours is None:
                min_pours = distance[state]
        for new_state in next_states(state, capacity):
            if new_state not in distance:
                if len(distance) >= max_states:
                    raise RuntimeError(f"Stopped: more than {max_states} reachable states")
                distance[new_state] = distance[state] + 1
                parents[new_state] = []
                queue.append(new_state)
            parents[new_state].append(state)

    # Backward BFS from the solution
    can_finish = set(solved_states)
    queue = deque(solved_states)
    while queue:
        state = queue.popleft()
        for parent in parents[state]:
            if parent not in can_finish:
                can_finish.add(parent)
                queue.append(parent)

    # A first pour is a trap if the solution can no longer be reached from it.
    first_pours = set(next_states(start, capacity))
    traps = 0
    for state in first_pours:
        if state not in can_finish:
            traps += 1
    first_move_traps = 0.0
    if first_pours:
        first_move_traps = traps / len(first_pours)

    return {
        "solvable": min_pours is not None,
        "min_pours": min_pours,
        "reachable_states": len(distance),
        "dead_end_ratio": 1 - len(can_finish) / len(distance),
        "free_slots": free_slots,
        "first_move_traps": first_move_traps,
    }


if __name__ == "__main__":
    level = [["R", "B", "R", "G"], ["G", "B", "G", "R"], ["B", "R", "B", "G"], [], []]
    print(analyse(level))
