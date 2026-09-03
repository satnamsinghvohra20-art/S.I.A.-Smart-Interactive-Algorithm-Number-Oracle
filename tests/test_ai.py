"""
Unit tests for AI guessers and Boss AI.
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from engine.ai_guesser import AIGuesser, BossAI


class TestAI(unittest.TestCase):

    def test_binary_search_ai_convergence(self):
        min_v = 1
        max_v = 100
        target = 73

        ai = AIGuesser(difficulty="hard", min_val=min_v, max_val=max_v)
        guesses = 0
        found = False

        while guesses < 10:
            g = ai.make_guess()
            guesses += 1
            if g == target:
                found = True
                break
            elif g < target:
                ai.update_feedback("too_low")
            else:
                ai.update_feedback("too_high")

        self.assertTrue(found)
        self.assertLessEqual(guesses, 7)  # ceil(log2(100)) = 7

    def test_boss_ai_generation_and_taunts(self):
        for boss_name in BossAI.BOSSES.keys():
            boss = BossAI(boss_name, 1, 100)
            self.assertEqual(boss.name, boss_name)
            taunt = boss.get_taunt()
            self.assertIsInstance(taunt, str)
            self.assertTrue(len(taunt) > 0)
            g = boss.make_guess()
            self.assertTrue(1 <= g <= 100)


if __name__ == "__main__":
    unittest.main()
