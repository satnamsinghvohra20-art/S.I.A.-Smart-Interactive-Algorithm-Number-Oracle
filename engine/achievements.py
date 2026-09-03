"""
Achievements & Trophies Management Module.
Tracks and unlocks player badges, trophies, and milestone rewards.
"""

import math
from typing import Dict, List, Any, Optional

ACHIEVEMENT_DEFINITIONS: Dict[str, Dict[str, Any]] = {
    "FIRST_BLOOD": {
        "id": "FIRST_BLOOD",
        "name": "🎯 First Blood",
        "desc": "Win your first number guessing match.",
        "icon": "🎯",
        "xp_reward": 50,
        "coin_reward": 25,
    },
    "BULLSEYE": {
        "id": "BULLSEYE",
        "name": "🎯 Bullseye!",
        "desc": "Guess the secret number on the very 1st try (1 in 100 luck!).",
        "icon": "✨",
        "xp_reward": 200,
        "coin_reward": 100,
    },
    "BINARY_MASTER": {
        "id": "BINARY_MASTER",
        "name": "🧠 Binary Master",
        "desc": "Win in <= ceil(log2(N)) attempts (optimal search efficiency).",
        "icon": "⚡",
        "xp_reward": 100,
        "coin_reward": 50,
    },
    "SPEED_DEMON": {
        "id": "SPEED_DEMON",
        "name": "⚡ Speed Demon",
        "desc": "Win a game in under 5.0 seconds.",
        "icon": "⏱️",
        "xp_reward": 150,
        "coin_reward": 75,
    },
    "CLUTCH_KING": {
        "id": "CLUTCH_KING",
        "name": "👑 Clutch King",
        "desc": "Win on your very last remaining attempt or final second.",
        "icon": "❤️",
        "xp_reward": 120,
        "coin_reward": 60,
    },
    "CENTURION": {
        "id": "CENTURION",
        "name": "💯 Centurion",
        "desc": "Win 100 total games across all modes.",
        "icon": "🏆",
        "xp_reward": 500,
        "coin_reward": 250,
    },
    "BIG_BRAIN": {
        "id": "BIG_BRAIN",
        "name": "🧩 Big Brain",
        "desc": "Win in Hardcore or Blindfolded mode.",
        "icon": "🔮",
        "xp_reward": 150,
        "coin_reward": 80,
    },
    "SHERLOCK": {
        "id": "SHERLOCK",
        "name": "🔍 Sherlock",
        "desc": "Win on Hard or higher difficulty without using any hints.",
        "icon": "🕵️",
        "xp_reward": 120,
        "coin_reward": 60,
    },
    "RICHIE_RICH": {
        "id": "RICHIE_RICH",
        "name": "💰 Richie Rich",
        "desc": "Accumulate 1,000 total game coins in your profile.",
        "icon": "🪙",
        "xp_reward": 250,
        "coin_reward": 150,
    },
    "DAILY_DEVOTEE": {
        "id": "DAILY_DEVOTEE",
        "name": "📅 Daily Devotee",
        "desc": "Successfully complete a Daily Challenge round.",
        "icon": "🌟",
        "xp_reward": 100,
        "coin_reward": 50,
    },
    "BOSS_SLAYER": {
        "id": "BOSS_SLAYER",
        "name": "👾 Boss Slayer",
        "desc": "Defeat an AI Boss in Boss Rush Mode.",
        "icon": "⚔️",
        "xp_reward": 200,
        "coin_reward": 100,
    },
    "STREAK_TITAN": {
        "id": "STREAK_TITAN",
        "name": "🔥 Streak Titan",
        "desc": "Achieve a consecutive win streak of 10 or more.",
        "icon": "🌋",
        "xp_reward": 300,
        "coin_reward": 200,
    }
}


class AchievementManager:
    """Evaluates and awards achievements during match events."""

    @staticmethod
    def check_match_achievements(
        profile_unlocked: List[str],
        won: bool,
        guesses: int,
        elapsed_seconds: float,
        range_size: int,
        attempts_left: int,
        max_attempts: int,
        mode_name: str,
        difficulty_name: str,
        hints_used: int,
        total_wins: int,
        current_streak: int,
        total_coins: int
    ) -> List[Dict[str, Any]]:
        """Returns a list of newly unlocked achievements."""
        newly_unlocked = []

        if not won:
            return newly_unlocked

        def unlock(ach_id: str):
            if ach_id not in profile_unlocked and ach_id in ACHIEVEMENT_DEFINITIONS:
                newly_unlocked.append(ACHIEVEMENT_DEFINITIONS[ach_id])

        # 1. First Blood
        if total_wins >= 1:
            unlock("FIRST_BLOOD")

        # 2. Bullseye
        if guesses == 1:
            unlock("BULLSEYE")

        # 3. Binary Master
        optimal_guesses = math.ceil(math.log2(range_size)) if range_size > 1 else 1
        if guesses <= optimal_guesses:
            unlock("BINARY_MASTER")

        # 4. Speed Demon
        if elapsed_seconds <= 5.0 and elapsed_seconds > 0:
            unlock("SPEED_DEMON")

        # 5. Clutch King
        if max_attempts > 0 and attempts_left == 0:
            unlock("CLUTCH_KING")

        # 6. Centurion
        if total_wins >= 100:
            unlock("CENTURION")

        # 7. Big Brain
        if mode_name in ("blindfolded", "hardcore"):
            unlock("BIG_BRAIN")

        # 8. Sherlock
        if difficulty_name in ("hard", "expert", "nightmare") and hints_used == 0:
            unlock("SHERLOCK")

        # 9. Richie Rich
        if total_coins >= 1000:
            unlock("RICHIE_RICH")

        # 10. Daily Devotee
        if mode_name == "daily_challenge":
            unlock("DAILY_DEVOTEE")

        # 11. Boss Slayer
        if mode_name == "boss_rush":
            unlock("BOSS_SLAYER")

        # 12. Streak Titan
        if current_streak >= 10:
            unlock("STREAK_TITAN")

        return newly_unlocked
