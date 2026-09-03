"""
AI Guesser & Boss Opponents Module.
Implements Binary Search AI, Smart Random AI, Minimax, and 5 distinct Boss AI personalities.
"""

import math
import random
from typing import Tuple, Dict, Any, Optional


class AIGuesser:
    """Standard AI guesser with selectable difficulty algorithms."""

    def __init__(self, difficulty: str = "medium", min_val: int = 1, max_val: int = 100):
        self.difficulty = difficulty.lower()
        self.current_min = min_val
        self.current_max = max_val
        self.last_guess: Optional[int] = None
        self.guess_count = 0

    def reset(self, min_val: int, max_val: int):
        self.current_min = min_val
        self.current_max = max_val
        self.last_guess = None
        self.guess_count = 0

    def update_feedback(self, feedback: str):
        """Update search bounds based on 'too_high' or 'too_low' feedback."""
        if self.last_guess is None:
            return

        if feedback == "too_high":
            self.current_max = min(self.current_max, self.last_guess - 1)
        elif feedback == "too_low":
            self.current_min = max(self.current_min, self.last_guess + 1)

        # Safety clamp
        if self.current_min > self.current_max:
            self.current_min = self.current_max

    def make_guess(self) -> int:
        """Calculates next guess according to AI intelligence level."""
        self.guess_count += 1
        if self.current_min >= self.current_max:
            self.last_guess = self.current_min
            return self.current_min

        if self.difficulty == "easy":
            # Pure random bounded
            guess = random.randint(self.current_min, self.current_max)
        elif self.difficulty == "medium":
            # 70% binary search, 30% slight offset
            if random.random() < 0.7:
                guess = (self.current_min + self.current_max) // 2
            else:
                span = self.current_max - self.current_min
                offset = max(1, span // 6)
                mid = (self.current_min + self.current_max) // 2
                guess = random.randint(max(self.current_min, mid - offset), min(self.current_max, mid + offset))
        elif self.difficulty in ("hard", "expert", "nightmare"):
            # Optimal Binary Search (Information Theory Maximum)
            guess = (self.current_min + self.current_max) // 2
        else:
            guess = (self.current_min + self.current_max) // 2

        self.last_guess = guess
        return guess


class BossAI:
    """Boss opponents with distinct puzzle mechanics and dialogue personalities."""

    BOSSES = {
        "Glitch-9000": {
            "title": "👾 Glitch-9000 (Corrupted Subroutine)",
            "style": "Erratic Jumps",
            "hp": 3,
            "taunts": [
                "01000111 01010101 01000101 01010011 01010011!",
                "SYSTEM OVERFLOW! Your guesses are inefficient human!",
                "Re-routing calculation buffers...",
                "FATAL ERROR 404: Your victory was not found!"
            ],
            "defeat": "Core dump generated... Shutting down..."
        },
        "Professor Fibonacci": {
            "title": "📐 Professor Fibonacci (The Mathematician)",
            "style": "Golden Ratio Pivots",
            "hp": 4,
            "taunts": [
                "Numbers are the language of the universe, dear student!",
                "Have you considered the Golden Ratio φ in your calculation?",
                "Fascinating! A non-optimal distribution of guesses.",
                "Q.E.D. - I am closing in on your secret!"
            ],
            "defeat": "Incredible! Your logical deduction exceeds my proof!"
        },
        "The Binary Oracle": {
            "title": "🔮 The Binary Oracle (High Priestess of Log2)",
            "style": "Pure Minimax Efficiency",
            "hp": 5,
            "taunts": [
                "I cut the universe in half with every breath.",
                "Your probability converges to zero.",
                "O(log N) is my domain. You cannot outpace math.",
                "The search space crumbles before me."
            ],
            "defeat": "Impossible... You broke the theoretical bounds!"
        },
        "Chaos Gremlin": {
            "title": "👹 Chaos Gremlin (Lord of RNG)",
            "style": "Trickster Traps",
            "hp": 5,
            "taunts": [
                "Hehehe! Is it high? Is it low? Who knows?!",
                "Swapping your lucky charms right now!",
                "Catch me if you can, tiny guesser!",
                "Chaos is the only true constant!"
            ],
            "defeat": "Blargh! My lucky dice failed me!"
        },
        "Lord Overclock": {
            "title": "⚡ Lord Overclock (Final Apex Boss)",
            "style": "Adaptive Neural Engine",
            "hp": 6,
            "taunts": [
                "Running at 9.9 GHz! You are hopelessly lagging.",
                "My thermal throttles are off! Witness maximum compute!",
                "Every microsecond brings your inevitable defeat.",
                "Bow before pure silicone supremacy!"
            ],
            "defeat": "Overheating... Thermal shutdown in 3... 2... 1..."
        }
    }

    def __init__(self, boss_name: str, min_val: int = 1, max_val: int = 100):
        if boss_name not in self.BOSSES:
            boss_name = "The Binary Oracle"
        self.name = boss_name
        self.data = self.BOSSES[boss_name]
        self.hp = self.data["hp"]
        self.max_hp = self.hp
        self.current_min = min_val
        self.current_max = max_val
        self.last_guess: Optional[int] = None
        self.guess_count = 0

    def reset(self, min_val: int, max_val: int):
        self.current_min = min_val
        self.current_max = max_val
        self.last_guess = None
        self.guess_count = 0

    def get_taunt(self) -> str:
        return random.choice(self.data["taunts"])

    def update_feedback(self, feedback: str):
        if self.last_guess is None:
            return
        if feedback == "too_high":
            self.current_max = min(self.current_max, self.last_guess - 1)
        elif feedback == "too_low":
            self.current_min = max(self.current_min, self.last_guess + 1)
        if self.current_min > self.current_max:
            self.current_min = self.current_max

    def make_guess(self) -> int:
        self.guess_count += 1
        if self.current_min >= self.current_max:
            self.last_guess = self.current_min
            return self.current_min

        span = self.current_max - self.current_min
        if self.name == "Professor Fibonacci":
            # Golden ratio pivot ~ 0.618
            pivot = int(self.current_min + span * 0.618)
            guess = max(self.current_min, min(self.current_max, pivot))
        elif self.name == "Glitch-9000":
            # 50% binary, 50% random jump
            if random.random() < 0.5:
                guess = (self.current_min + self.current_max) // 2
            else:
                guess = random.randint(self.current_min, self.current_max)
        elif self.name == "Chaos Gremlin":
            # Asymmetric guess
            ratio = random.uniform(0.3, 0.7)
            guess = int(self.current_min + span * ratio)
        else:
            # Binary Oracle / Lord Overclock: Exact midpoint
            guess = (self.current_min + self.current_max) // 2

        self.last_guess = guess
        return guess
