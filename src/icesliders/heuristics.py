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


def _mobility_with_exits(state, player):
    destinations = _legal_destinations(state, player)
    exits = 0
    for row, col in destinations:
        # The old position stays blocked. A free neighbor gives one exit direction.
        for dr, dc in DIRECTIONS:
            if state.is_legal_location((row + dr, col + dc)):
                exits += 1
    return 4 * len(destinations) + exits


def advanced_heuristic(curr_state):
    """Favor immediate mobility and landing squares with onward options."""
    return _mobility_with_exits(curr_state, 1) - _mobility_with_exits(curr_state, 2)
