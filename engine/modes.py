"""
Game Modes & Difficulty Configurations Module.
Defines 15 Game Modes, Difficulty presets, and their operational parameters.
"""

from enum import Enum
from typing import Dict, Any


class GameMode(Enum):
    CLASSIC = "classic"
    TIME_ATTACK = "time_attack"
    SURVIVAL = "survival"
    REVERSE = "reverse"
    AI_BATTLE = "ai_battle"
    LOCAL_2P = "local_2p"
    WARM_COLD = "warm_cold"
    MYSTERY_MATH = "mystery_math"
    BULLS_AND_COWS = "bulls_and_cows"
    RANGE_SQUEEZE = "range_squeeze"
    BLINDFOLDED = "blindfolded"
    ENDLESS_STREAK = "endless_streak"
    DAILY_CHALLENGE = "daily_challenge"
    BOSS_RUSH = "boss_rush"
    CUSTOM_SANDBOX = "custom_sandbox"


class Difficulty(Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"
    EXPERT = "expert"
    NIGHTMARE = "nightmare"
    NEGATIVE_RANGE = "negative_range"
    DECIMAL = "decimal"
    CUSTOM = "custom"


DIFFICULTY_CONFIGS: Dict[Difficulty, Dict[str, Any]] = {
    Difficulty.EASY: {
        "name": "Easy",
        "min": 1,
        "max": 50,
        "max_attempts": 12,
        "time_limit": 60,
        "base_xp": 40,
        "base_coins": 20,
        "desc": "Range: 1-50 | Generous attempts & rich hints"
    },
    Difficulty.MEDIUM: {
        "name": "Medium",
        "min": 1,
        "max": 100,
        "max_attempts": 8,
        "time_limit": 45,
        "base_xp": 80,
        "base_coins": 40,
        "desc": "Range: 1-100 | Standard 8 attempts"
    },
    Difficulty.HARD: {
        "name": "Hard",
        "min": 1,
        "max": 500,
        "max_attempts": 7,
        "time_limit": 30,
        "base_xp": 150,
        "base_coins": 80,
        "desc": "Range: 1-500 | 7 attempts & tight timing"
    },
    Difficulty.EXPERT: {
        "name": "Expert",
        "min": 1,
        "max": 1000,
        "max_attempts": 6,
        "time_limit": 25,
        "base_xp": 250,
        "base_coins": 150,
        "desc": "Range: 1-1000 | 6 attempts, high precision"
    },
    Difficulty.NIGHTMARE: {
        "name": "Nightmare",
        "min": 1,
        "max": 10000,
        "max_attempts": 10,
        "time_limit": 20,
        "base_xp": 500,
        "base_coins": 300,
        "desc": "Range: 1-10,000 | Extreme challenge"
    },
    Difficulty.NEGATIVE_RANGE: {
        "name": "Negative Range",
        "min": -50,
        "max": 50,
        "max_attempts": 8,
        "time_limit": 45,
        "base_xp": 100,
        "base_coins": 50,
        "desc": "Range: -50 to +50 | Integers with sign"
    },
    Difficulty.DECIMAL: {
        "name": "Decimal Float",
        "min": 0,
        "max": 100,
        "max_attempts": 10,
        "time_limit": 60,
        "base_xp": 150,
        "base_coins": 75,
        "desc": "Range: 0.0 to 100.0 with decimal hints"
    },
    Difficulty.CUSTOM: {
        "name": "Custom",
        "min": 1,
        "max": 100,
        "max_attempts": 10,
        "time_limit": 0,
        "base_xp": 60,
        "base_coins": 30,
        "desc": "User configured custom bounds"
    }
}

MODE_CONFIGS: Dict[GameMode, Dict[str, Any]] = {
    GameMode.CLASSIC: {
        "name": "Classic Mode",
        "icon": "🎯",
        "desc": "Standard guessing game with high/low clues and score tracking.",
        "rules": "Guess the random secret number within your allowed attempts."
    },
    GameMode.TIME_ATTACK: {
        "name": "Time Attack",
        "icon": "⚡",
        "desc": "Beat the ticking countdown timer! Bonus points for speed.",
        "rules": "Guess as fast as possible before time expires."
    },
    GameMode.SURVIVAL: {
        "name": "Survival Hearts",
        "icon": "❤️",
        "desc": "Finite heart lives (❤️❤️❤️). Wrong guesses cost hearts!",
        "rules": "Maintain your hearts across multiple consecutive rounds."
    },
    GameMode.REVERSE: {
        "name": "Reverse Guesser (AI Guesses)",
        "icon": "🤖",
        "desc": "Think of a number and let the computer AI attempt to deduce it!",
        "rules": "Tell the computer whether its guess is higher, lower, or correct."
    },
    GameMode.AI_BATTLE: {
        "name": "AI Battle Duel",
        "icon": "⚔️",
        "desc": "Turn-based duel against AI. First to guess the secret number wins!",
        "rules": "Take turns guessing against the AI bot. Use strategy to beat it."
    },
    GameMode.LOCAL_2P: {
        "name": "Pass & Play 2-Player Duel",
        "icon": "👥",
        "desc": "2 Players take turns on the same device to guess the number first.",
        "rules": "Player 1 vs Player 2 alternating turns."
    },
    GameMode.WARM_COLD: {
        "name": "Warm / Cold Proximity",
        "icon": "🌡️",
        "desc": "Instead of higher/lower, get temperature feedback (Boiling, Warm, Freezing)!",
        "rules": "Use temperature proximity to home in on the secret number."
    },
    GameMode.MYSTERY_MATH: {
        "name": "Mystery Math Riddles",
        "icon": "📐",
        "desc": "Receive mathematical riddles (primes, factors, sums) on each turn!",
        "rules": "Solve mathematical clues to deduce the target number."
    },
    GameMode.BULLS_AND_COWS: {
        "name": "Bulls & Cows (Mastermind)",
        "icon": "🐂",
        "desc": "4-digit secret code deduction! Bulls = correct position, Cows = wrong position.",
        "rules": "Guess the 4-digit code using Bulls (exact) and Cows (misplaced) clues."
    },
    GameMode.RANGE_SQUEEZE: {
        "name": "Range Squeeze (Shrinking Box)",
        "icon": "🗜️",
        "desc": "The valid boundary visibly shrinks after every single guess!",
        "rules": "Watch the search window squeeze tighter with each turn."
    },
    GameMode.BLINDFOLDED: {
        "name": "Blindfolded / Hardcore",
        "icon": "🙈",
        "desc": "No high/low feedback provided until your final 2 attempts!",
        "rules": "Only receives 'Incorrect' feedback. Test your pure deductive intuition."
    },
    GameMode.ENDLESS_STREAK: {
        "name": "Endless Streak Multiplier",
        "icon": "🔥",
        "desc": "Chain consecutive wins with escalating range and score multipliers!",
        "rules": "How high of a win streak can you build without failing once?"
    },
    GameMode.DAILY_CHALLENGE: {
        "name": "Daily Seeded Challenge",
        "icon": "📅",
        "desc": "Deterministic daily puzzle shared with everyone on today's calendar date.",
        "rules": "Same number generated for today for everyone worldwide."
    },
    GameMode.BOSS_RUSH: {
        "name": "Boss Rush Gauntlet",
        "icon": "👾",
        "desc": "Defeat 5 AI bosses with unique puzzle abilities and special constraints!",
        "rules": "Battle through Glitch-9000, Professor Fibonacci, Binary Oracle, and Lord Overclock."
    },
    GameMode.CUSTOM_SANDBOX: {
        "name": "Custom Sandbox",
        "icon": "🛠️",
        "desc": "Configure custom min, max, attempt count, timer, and RNG seeds.",
        "rules": "Freely customize all game variables and rules."
    }
}
