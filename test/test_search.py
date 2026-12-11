import io
import sys
import unittest
from unittest.mock import Mock, patch
from contextlib import redirect_stdout
from itertools import permutations, product
from pathlib import Path

import numpy as np

# The supplied game engine imports sibling modules as a standalone script.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "icesliders"))
import icesliders
import game_engine
import alpha_beta_iceSliders as exact
import heuristic_alpha_beta_iceSliders as limited
import minimax_iceSliders as reference
from game_engine import play_iceSliders
from game_state import game_state
from heuristics import advanced_heuristic, base_heuristic
from player_agent import player_agent, player_agent_heuristics


class SearchTests(unittest.TestCase):
    def test_demo_entrypoint_arguments_select_one_or_more_demos(self):
        with patch("icesliders.game_engine.start_demo") as start_demo:
            icesliders.main([])
            start_demo.assert_called_once_with(None)
            icesliders.main(["--alphabeta", "--adv-heuristics"])
            start_demo.assert_called_with(["alphabeta", "adv-heuristics"])

    def test_start_demo_runs_selected_functions_in_order(self):
        with patch.object(game_engine, "play_with_minimax") as minimax, \
             patch.object(game_engine, "play_with_heuristics") as heuristic:
            game_engine.start_demo(["minimax", "heuristics"])
            minimax.assert_called_once_with()
            heuristic.assert_called_once_with()

    def test_all_starting_pairs_on_two_by_three_board(self):
        squares = product(range(2), range(3))
        for first, second in permutations(squares, 2):
            for turn, oracle, search, depth_search in (
                (1, reference.maximin, exact.alphabeta_max, limited.alphabeta_max_h),
                (2, reference.minimax, exact.alphabeta_min, limited.alphabeta_min_h),
            ):
                with self.subTest(first=first, second=second, turn=turn):
                    state = game_state(np.zeros((2, 3)), first, second, turn)
                    expected, move = oracle(state)
                    for value, child in (search(state), depth_search(state, base_heuristic, 4)):
                        self.assertEqual(value, expected)
                        self.assertEqual(child.get_prev_player_location(), move.get_prev_player_location())

    def test_terminal_overrides_depth_cutoff(self):
        heuristic = Mock(side_effect=AssertionError("terminal state reached heuristic"))
        for turn, search, expected in ((1, limited.alphabeta_max_h, -1000),
                                       (2, limited.alphabeta_min_h, 1000)):
            state = game_state(np.zeros((2, 1)), (0, 0), (1, 0), turn)
            self.assertEqual(search(state, heuristic, 0), (expected, None))

    def test_depth_zero_and_one_for_both_players(self):
        def evaluate(state):
            row, col = state.get_prev_player_location()
            return 10 * row + col

        for turn, search, choose in ((1, limited.alphabeta_max_h, max),
                                     (2, limited.alphabeta_min_h, min)):
            state = game_state(np.zeros((4, 4)), (1, 1), (2, 2), turn)
            self.assertEqual(search(state, evaluate, 0), (evaluate(state), None))
            best = choose(state.get_moves(), key=evaluate)
            value, child = search(state, evaluate, 1)
            self.assertEqual((value, child.get_prev_player_location()),
                             (evaluate(best), best.get_prev_player_location()))

    def test_cutoff_returns_no_move_and_skips_remaining_child(self):
        for search, extra, alpha, beta in (
            (exact.maximin, (), -1000, 5), (exact.minimax, (), 5, 1000),
            (limited.maximin, (1, base_heuristic), -1000, 5),
            (limited.minimax, (1, base_heuristic), 5, 1000),
        ):
            with self.subTest(search=search):
                root, leaf, skipped = Mock(), Mock(), Mock()
                root.is_terminal.return_value = False
                root.get_moves.return_value = [leaf, skipped]
                leaf.is_terminal.return_value = True
                leaf.get_score.return_value = 5
                self.assertEqual(search(root, *extra, alpha, beta), (5, None))
                skipped.is_terminal.assert_not_called()

    def test_engine_plays_complete_game_with_both_agent_types(self):
        state = game_state(np.zeros((3, 4)), (0, 0), (2, 3), 1)
        output = io.StringIO()
        with redirect_stdout(output):
            play_iceSliders(player_agent(exact.alphabeta_max),
                            player_agent_heuristics(limited.alphabeta_min_h, advanced_heuristic, 2),
                            state)
        self.assertTrue(state.is_terminal())
        self.assertIn(f"Player {3 - state.get_curr_player()} is the winner", output.getvalue())
