"""
Unit tests for GameEngine.
"""

import unittest
import os
import sys

# Add project root to sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from engine.game_engine import GameEngine, GameState
from engine.modes import GameMode, Difficulty
from engine.storage import StorageManager
from engine.audio import SoundEngine


class TestGameEngine(unittest.TestCase):

    def setUp(self):
        self.test_storage_path = "test_game_data.json"
        self.storage = StorageManager(self.test_storage_path)
        self.sound = SoundEngine(enabled=False)
        self.engine = GameEngine(
            mode=GameMode.CLASSIC,
            difficulty=Difficulty.MEDIUM,
            storage=self.storage,
            sound=self.sound,
            seed=42
        )

    def tearDown(self):
        if os.path.exists(self.test_storage_path):
            os.remove(self.test_storage_path)

    def test_start_game_initialization(self):
        self.engine.start_game()
        self.assertEqual(self.engine.state, GameState.IN_PROGRESS)
        self.assertEqual(self.engine.current_min, 1)
        self.assertEqual(self.engine.current_max, 100)
        self.assertTrue(1 <= self.engine.answer <= 100)

    def test_guess_out_of_bounds(self):
        self.engine.start_game()
        res = self.engine.process_guess(150)
        self.assertFalse(res.is_game_over)
        self.assertIn("Out of bounds", res.message)

    def test_guess_too_low_and_too_high(self):
        self.engine.start_game()
        ans = self.engine.answer
        if ans > 1:
            res_low = self.engine.process_guess(ans - 1)
            self.assertIn("Too low", res_low.message)
            self.assertGreaterEqual(self.engine.current_min, ans - 1)
        if ans < 100:
            res_high = self.engine.process_guess(ans + 1)
            self.assertIn("Too high", res_high.message)
            self.assertLessEqual(self.engine.current_max, ans + 1)

    def test_correct_guess(self):
        self.engine.start_game()
        res = self.engine.process_guess(self.engine.answer)
        self.assertTrue(res.won)
        self.assertTrue(res.is_game_over)
        self.assertEqual(self.engine.state, GameState.WON)

    def test_cheat_codes(self):
        self.engine.start_game()
        res = self.engine.process_guess("/reveal")
        self.assertIn("CHEAT", res.message)
        self.assertEqual(res.details.get("answer"), self.engine.answer)

    def test_bulls_and_cows(self):
        b_engine = GameEngine(
            mode=GameMode.BULLS_AND_COWS,
            difficulty=Difficulty.MEDIUM,
            storage=self.storage,
            sound=self.sound
        )
        b_engine.start_game()
        self.assertEqual(len(b_engine.secret_code_str), 4)

        # Guess exact code
        res = b_engine.process_guess(b_engine.secret_code_str)
        self.assertTrue(res.won)
        self.assertTrue(res.is_game_over)


if __name__ == "__main__":
    unittest.main()
