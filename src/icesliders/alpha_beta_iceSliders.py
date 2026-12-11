from math import inf

def alphabeta_max(current_game):
    return maximin(current_game, -inf, inf)


def alphabeta_min(current_game):
    return minimax(current_game, -inf, inf)


def maximin(current_game, alpha=-inf, beta=inf):
    if current_game.is_terminal():
        return current_game.get_score(), None

    value = -inf
    best_move = None
    for move in current_game.get_moves():
        score, _ = minimax(move, alpha, beta)
        if best_move is None or score > value:
            value, best_move = score, move
        alpha = max(alpha, value)
        if alpha >= beta:
            return value, None
    return value, best_move



def minimax(current_game, alpha=-inf, beta=inf):
    if current_game.is_terminal():
        return current_game.get_score(), None

    value = inf
    best_move = None
    for move in current_game.get_moves():
        score, _ = maximin(move, alpha, beta)
        if best_move is None or score < value:
            value, best_move = score, move
        beta = min(beta, value)
        if alpha >= beta:
            return value, None
    return value, best_move
