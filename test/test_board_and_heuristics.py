import unittest

import numpy as np

from icesliders.game_state import game_state
from icesliders.heuristics import advanced_heuristic, base_heuristic


class BoardTests(unittest.TestCase):
    def test_slides_stop_before_obstacles_opponent_and_edge(self):
        board = np.zeros((4, 7), dtype=int)
        board[1, 0] = 1  # Previously occupied ice
        state = game_state(board, (1, 2), (1, 5), 1)
        self.assertEqual(set(state.potential_moves()), {(0, 2), (3, 2), (1, 1), (1, 4)})
        child = next(s for s in state.get_moves() if s.get_prev_player_location() == (3, 2))
        self.assertEqual(child.get_curr_player(), 2)
        self.assertEqual(child.get_grid()[1, 2], 1)
        self.assertEqual(child.get_grid()[2, 2], 0)
        self.assertEqual(state.get_grid()[3, 2], 0)

    def test_single_column(self):
        state = game_state(np.zeros((4, 1)), (0, 0), (3, 0), 1)
        self.assertEqual(state.potential_moves(), [(2, 0)])
        state.apply_move((2, 0))
        self.assertTrue(state.is_terminal())
        self.assertEqual(state.get_score(), 1000)

    def test_heuristics_use_player_one_perspective_without_mutating_state(self):
        scores = []
        for turn in (1, 2):
            state = game_state(np.zeros((3, 3)), (1, 1), (0, 0), turn)
            snapshot = state.get_grid().copy()
            self.assertEqual(base_heuristic(state), 2)
            scores.append(advanced_heuristic(state))
            self.assertEqual(state.get_curr_player(), turn)
            np.testing.assert_array_equal(state.get_grid(), snapshot)
        self.assertGreater(scores[0], 0)
        self.assertEqual(scores[0], scores[1])

    def test_advanced_distinguishes_landings_with_equal_mobility(self):
        board = np.zeros((2, 6), dtype=int)
        board[0, 2] = 2
        board[1, :] = 2
        state = game_state(board, (0, 0), (0, 5), 1)
        self.assertEqual(base_heuristic(state), 0)
        self.assertEqual(advanced_heuristic(state), -9)

    def test_advanced_favors_more_room_at_equal_mobility(self):
        board = np.zeros((2, 8), dtype=int)
        board[0, 3] = 2
        board[1, :] = 2
        state = game_state(board, (0, 0), (0, 7), 1)
        self.assertEqual(base_heuristic(state), 0)
        self.assertEqual(advanced_heuristic(state), -2)

    def test_base_heuristic_matches_vpl_board(self):
        for turn in (1, 2):
            with self.subTest(turn=turn):
                state = game_state(np.zeros((5, 5), dtype=int), (0, 1), (3, 3), turn)
                self.assertEqual(base_heuristic(state), -1)
