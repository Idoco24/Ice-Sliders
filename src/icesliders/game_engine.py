import numpy as np
from numpy.f2py import main

try:
    from . import (
        alpha_beta_iceSliders,
        heuristic_alpha_beta_iceSliders,
        heuristics,
        minimax_iceSliders,
    )
    from .game_state import game_state
    from .player_agent import player_agent, player_agent_heuristics
except ImportError:
    import alpha_beta_iceSliders
    import heuristic_alpha_beta_iceSliders
    import heuristics
    import minimax_iceSliders
    from game_state import game_state
    from player_agent import player_agent, player_agent_heuristics


def print_current_state(curr_state, player_turn):
    print(f"Current player is player {player_turn},"
          f" moved to {curr_state.get_player_locations()[player_turn]}."
          f"\nThe board is:\n"
          f"{curr_state.get_grid()}")


def play_iceSliders(player_1, player_2, init_state):
    players = {1: player_1, 2: player_2}
    curr_player = player_1
    player_turn = 1
    curr_state = init_state
    print(f"start board is:\n{curr_state.get_grid()}")
    while not curr_state.is_terminal():
        chosen_move = curr_player.get_next_move(curr_state)
        curr_state.apply_move(chosen_move)
        print_current_state(curr_state, player_turn)
        player_turn = curr_state.get_curr_player()
        curr_player = players[player_turn]
    print(f"\n\nPlayer {(player_turn % 2) + 1} is the winner!!")


def play_with_minimax():
    player_1 = player_agent(minimax_iceSliders.maximin)
    player_2 = player_agent(minimax_iceSliders.minimax)
    grid = np.zeros((5, 5), dtype=int)
    init_state = game_state(grid, (0, 1), (3, 3), 1)
    play_iceSliders(player_1, player_2, init_state)


def play_with_alpha_beta():
    player_1 = player_agent(alpha_beta_iceSliders.alphabeta_max)
    player_2 = player_agent(alpha_beta_iceSliders.alphabeta_min)
    grid = np.zeros((6, 6), dtype=int)
    init_state = game_state(grid, (0, 2), (5, 4), 1)
    play_iceSliders(player_1, player_2, init_state)


def play_with_heuristics():
    depth_player_1 = 6
    depth_player_2 = 6

    # try different depths, you can change the depth numbers, board size and locations
    # depth_player_1 = 6
    # depth_player_2 = 1

    # depth_player_1 = 1
    # depth_player_2 = 6

    player_1 = player_agent_heuristics(heuristic_alpha_beta_iceSliders.alphabeta_max_h, heuristics.base_heuristic,
                                       depth_player_1)
    player_2 = player_agent_heuristics(heuristic_alpha_beta_iceSliders.alphabeta_min_h, heuristics.base_heuristic,
                                       depth_player_2)
    grid = np.zeros((8, 8), dtype=int)
    init_state = game_state(grid, (1,1), (6, 6), 1)
    play_iceSliders(player_1, player_2, init_state)


def play_with_advanced_heuristics():
    depth_player_1 = 3
    depth_player_2 = 3
    #Does player 1 wins most of the games you play?
    player_1 = player_agent_heuristics(heuristic_alpha_beta_iceSliders.alphabeta_max_h, heuristics.advanced_heuristic,
                                       depth_player_1)
    player_2 = player_agent_heuristics(heuristic_alpha_beta_iceSliders.alphabeta_min_h, heuristics.base_heuristic,
                                       depth_player_2)
    grid = np.zeros((10, 10), dtype=int)
    init_state = game_state(grid, (0, 0), (3, 3), 1)
    play_iceSliders(player_1, player_2, init_state)


def start_demo(demos=None) -> None:
    """Run selected demos; run all four demos when no selection is provided."""
    demo_functions = (
        ("minimax", "Minimax", play_with_minimax),
        ("alphabeta", "Alpha-beta", play_with_alpha_beta),
        ("heuristics", "Base heuristic", play_with_heuristics),
        ("adv-heuristics", "Advanced heuristic", play_with_advanced_heuristics),
    )
    all_demos = tuple(entry[0] for entry in demo_functions)
    selected = tuple(demos) if demos else all_demos

    for demo in selected:
        entry = next((entry for entry in demo_functions if entry[0] == demo), None)
        if entry is None:
            raise ValueError(f"Unknown demo: {demo}")
        demo_name, name, run_demo = entry
        print(f"\n=== Demo {demo_name}: {name} ===")
        run_demo()

if __name__ == '__main__':
    start_demo()