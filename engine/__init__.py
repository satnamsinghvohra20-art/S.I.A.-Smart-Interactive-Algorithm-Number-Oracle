"""
Ultimate Python Number Guessing Game Engine Package.
Contains core game logic, AI opponents, hint systems, statistics, storage, and audio.
"""

import sys

# Ensure UTF-8 console output on Windows platforms
try:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

from .game_engine import GameEngine, GameState, RoundResult
from .modes import GameMode, Difficulty, MODE_CONFIGS, DIFFICULTY_CONFIGS
from .hints import HintEngine, HintType
from .ai_guesser import AIGuesser, BossAI
from .storage import StorageManager
from .stats import StatsAnalyzer
from .achievements import AchievementManager
from .localization import LocalizationManager, _
from .audio import SoundEngine
from .themes import ThemeManager

__all__ = [
    "GameEngine",
    "GameState",
    "RoundResult",
    "GameMode",
    "Difficulty",
    "MODE_CONFIGS",
    "DIFFICULTY_CONFIGS",
    "HintEngine",
    "HintType",
    "AIGuesser",
    "BossAI",
    "StorageManager",
    "StatsAnalyzer",
    "AchievementManager",
    "LocalizationManager",
    "_",
    "SoundEngine",
    "ThemeManager",
]
