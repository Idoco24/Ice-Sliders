DIRECTIONS = ((-1, 0), (0, -1), (0, 1), (1, 0))


def _legal_destinations(state, player):
    location = state.get_player_locations()[player]
    destinations = []
    for direction in DIRECTIONS:
        state.add_moves_in_direction(location, direction, destinations)
    return destinations


def base_heuristic(curr_state):
    """Mobility advantage from player one's perspective."""
    return len(_legal_destinations(curr_state, 1)) - len(_legal_destinations(curr_state, 2))


def _mobility_score(state, player):
    destinations = _legal_destinations(state, player)
    exit_counts = []
    for row, col in destinations:
        # The old position stays blocked after landing.
        exit_counts.append(sum(
            state.is_legal_location((row + dr, col + dc)) for dr, dc in DIRECTIONS
        ))
    landings_with_exits = sum(count > 0 for count in exit_counts)
    best_landing = max(exit_counts, default=0)
    return 2 * len(destinations) + sum(exit_counts) + 3 * (landings_with_exits + best_landing)


def _reachable_area(free, start):
    """Count the free squares connected to the player by orthogonal steps."""
    reached = set()
    pending = [start]
    while pending:
        row, col = pending.pop()
        for dr, dc in DIRECTIONS:
            neighbor = (row + dr, col + dc)
            if neighbor in free and neighbor not in reached:
                reached.add(neighbor)
                pending.append(neighbor)
    return len(reached)


def advanced_heuristic(curr_state):
    """Score mobility, safe landings and reachable area for player one."""
    grid = curr_state.get_grid()
    rows, cols = grid.shape
    free = {(row, col) for row in range(rows) for col in range(cols) if grid[row, col] == 0}
    locations = curr_state.get_player_locations()
    area_advantage = _reachable_area(free, locations[1]) - _reachable_area(free, locations[2])
    mobility_advantage = _mobility_score(curr_state, 1) - _mobility_score(curr_state, 2)
    score = mobility_advantage + 2 * area_advantage
    # The game engine scores terminal wins and losses at +/-1000.
    return max(-999, min(999, score))
