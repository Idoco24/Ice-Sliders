from math import inf



def alphabeta_max_h(current_game, _heuristic, depth=3):
    return maximin(current_game, depth, _heuristic, -inf, inf)


def alphabeta_min_h(current_game, _heuristic, depth=3):
    return minimax(current_game, depth, _heuristic, -inf, inf)


def maximin(current_game, depth, heuristic, alpha=-inf, beta=inf):
    if current_game.is_terminal():
        return current_game.get_score(), None
    if depth <= 0:
        return heuristic(current_game), None

    value = -inf
    best_move = None
    for move in current_game.get_moves():
        score, _ = minimax(move, depth - 1, heuristic, alpha, beta)
        if best_move is None or score > value:
            value, best_move = score, move
        alpha = max(alpha, value)
        if alpha >= beta:
            return value, None
    return value, best_move



def minimax(current_game, depth, heuristic, alpha=-inf, beta=inf):
    if current_game.is_terminal():
        return current_game.get_score(), None
    if depth <= 0:
        return heuristic(current_game), None

    value = inf
    best_move = None
    for move in current_game.get_moves():
        score, _ = maximin(move, depth - 1, heuristic, alpha, beta)
        if best_move is None or score < value:
            value, best_move = score, move
        beta = min(beta, value)
        if alpha >= beta:
            return value, None
    return value, best_move
