"""
Persistent Storage, Profile Management & Data Exporter Module.
Handles saving profiles, high scores, match replays, CSV exports, and match reports in JSON/CSV/MD.
"""

import json
import os
import csv
import time
from typing import Dict, List, Any, Optional, Tuple

DEFAULT_STORAGE_FILE = "game_data.json"

DEFAULT_PROFILE = {
    "name": "Player 1",
    "level": 1,
    "xp": 0,
    "coins": 100,
    "title": "Novice Guesser",
    "avatar": "🧙",
    "total_played": 0,
    "total_won": 0,
    "current_streak": 0,
    "best_streak": 0,
    "achievements": [],
    "match_history": [],
    "best_scores": {},  # mode -> lowest guess count
    "active_session": None,
    "settings": {
        "theme": "cyberpunk",
        "sound": True,
        "tts": False,
        "language": "en",
        "colorblind": False
    }
}

LEVEL_TITLES = [
    (1, "Novice Guesser"),
    (3, "Number Apprentice"),
    (5, "Logical Scout"),
    (10, "Binary Seeker"),
    (15, "Math Wizard"),
    (20, "Probability Mage"),
    (30, "Algorithm Master"),
    (50, "Grandmaster of Numbers"),
    (75, "Oracle of Infinity"),
    (100, "God of Deduction")
]


class StorageManager:
    """Handles persistent file storage and data serialization."""

    def __init__(self, filepath: str = DEFAULT_STORAGE_FILE):
        self.filepath = filepath
        self.data: Dict[str, Any] = {
            "profiles": {"default": DEFAULT_PROFILE.copy()},
            "active_profile": "default",
            "leaderboard": [],
            "daily_records": {},
            "replays": []
        }
        self.load()

    def load(self):
        """Loads data from JSON file if exists."""
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                    if isinstance(loaded, dict):
                        self.data.update(loaded)
            except Exception:
                pass
        else:
            self.save()

    def save(self):
        """Saves current state to JSON file."""
        try:
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump(self.data, f, indent=2, ensure_ascii=False)
        except Exception:
            pass

    def get_active_profile(self) -> Dict[str, Any]:
        p_id = self.data.get("active_profile", "default")
        if p_id not in self.data["profiles"]:
            self.data["profiles"][p_id] = DEFAULT_PROFILE.copy()
        return self.data["profiles"][p_id]

    def create_profile(self, name: str) -> str:
        p_id = name.lower().replace(" ", "_")
        if p_id not in self.data["profiles"]:
            p = DEFAULT_PROFILE.copy()
            p["name"] = name
            p["achievements"] = []
            p["match_history"] = []
            p["best_scores"] = {}
            self.data["profiles"][p_id] = p
        self.data["active_profile"] = p_id
        self.save()
        return p_id

    def switch_profile(self, p_id: str) -> bool:
        if p_id in self.data["profiles"]:
            self.data["active_profile"] = p_id
            self.save()
            return True
        return False

    def list_profiles(self) -> List[Dict[str, Any]]:
        return [{"id": k, "name": v.get("name", k), "level": v.get("level", 1)} for k, v in self.data["profiles"].items()]

    def add_xp_and_coins(self, xp_gain: int, coins_gain: int) -> Tuple[bool, int, str]:
        profile = self.get_active_profile()
        profile["xp"] = profile.get("xp", 0) + xp_gain
        profile["coins"] = profile.get("coins", 0) + coins_gain

        old_level = profile.get("level", 1)
        # 100 XP per level scaling
        new_level = max(1, 1 + int((profile["xp"] ** 0.5) / 3.0))

        leveled_up = new_level > old_level
        if leveled_up:
            profile["level"] = new_level
            # Update title
            new_title = "Novice Guesser"
            for lvl, t in LEVEL_TITLES:
                if new_level >= lvl:
                    new_title = t
            profile["title"] = new_title

        self.save()
        return leveled_up, new_level, profile.get("title", "Novice Guesser")

    def record_match(self, match_data: Dict[str, Any]):
        """Records a completed game round into profile and leaderboard."""
        profile = self.get_active_profile()
        profile["total_played"] = profile.get("total_played", 0) + 1

        won = match_data.get("won", False)
        if won:
            profile["total_won"] = profile.get("total_won", 0) + 1
            profile["current_streak"] = profile.get("current_streak", 0) + 1
            if profile["current_streak"] > profile.get("best_streak", 0):
                profile["best_streak"] = profile["current_streak"]

            mode = match_data.get("mode", "classic")
            guesses = match_data.get("guesses", 999)
            best_scores = profile.setdefault("best_scores", {})
            if mode not in best_scores or guesses < best_scores[mode]:
                best_scores[mode] = guesses
        else:
            profile["current_streak"] = 0

        # Prepend to history (keep last 100)
        history = profile.setdefault("match_history", [])
        history.insert(0, match_data)
        if len(history) > 100:
            profile["match_history"] = history[:100]

        # Add to global leaderboard
        if won:
            entry = {
                "player": profile.get("name", "Player"),
                "mode": match_data.get("mode", "classic"),
                "difficulty": match_data.get("difficulty", "medium"),
                "guesses": match_data.get("guesses", 0),
                "score": match_data.get("score", 0),
                "time_sec": match_data.get("time_seconds", 0),
                "timestamp": match_data.get("timestamp", int(time.time()))
            }
            self.data.setdefault("leaderboard", []).append(entry)
            # Sort leaderboard by score descending, then guesses ascending
            self.data["leaderboard"].sort(key=lambda x: (-x["score"], x["guesses"], x["time_sec"]))
            self.data["leaderboard"] = self.data["leaderboard"][:100]

        self.save()

    def record_replay(self, replay_data: Dict[str, Any]):
        """Stores step-by-step match replay."""
        replays = self.data.setdefault("replays", [])
        replays.insert(0, replay_data)
        if len(replays) > 30:
            self.data["replays"] = replays[:30]
        self.save()

    def export_csv(self, filename: str = "export_stats.csv") -> str:
        """Exports profile history to CSV format."""
        profile = self.get_active_profile()
        history = profile.get("match_history", [])
        if not history:
            return "No match history available to export."

        keys = ["timestamp", "mode", "difficulty", "won", "guesses", "score", "time_seconds", "answer", "hints_used"]
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore")
            writer.writeheader()
            for row in history:
                writer.writerow(row)
        return f"Successfully exported {len(history)} match records to {filename}"

    def export_markdown_report(self, filename: str = "match_report.md") -> str:
        """Generates a Markdown statistics report."""
        profile = self.get_active_profile()
        history = profile.get("match_history", [])
        won_count = profile.get("total_won", 0)
        total_played = profile.get("total_played", 0)
        win_rate = round((won_count / total_played * 100.0), 1) if total_played > 0 else 0

        lines = [
            f"# 📊 Number Guessing Game Report - {profile.get('name')}",
            f"- **Rank / Title**: {profile.get('title')} (Level {profile.get('level')})",
            f"- **XP / Coins**: {profile.get('xp')} XP | 🪙 {profile.get('coins')} Coins",
            f"- **Total Matches**: {total_played} (Won: {won_count}, Win Rate: {win_rate}%)",
            f"- **Streaks**: Current: {profile.get('current_streak')} | Best: {profile.get('best_streak')}",
            f"- **Achievements Unlocked**: {len(profile.get('achievements', []))}",
            "",
            "## 🏆 Recent Match Log (Top 10)",
            "| Date/Time | Mode | Difficulty | Result | Guesses | Score | Time (s) |",
            "|---|---|---|---|---|---|---|"
        ]

        for m in history[:10]:
            t_str = time.strftime("%Y-%m-%d %H:%M", time.localtime(m.get("timestamp", time.time())))
            res = "✅ Won" if m.get("won") else "❌ Lost"
            lines.append(f"| {t_str} | {m.get('mode')} | {m.get('difficulty')} | {res} | {m.get('guesses')} | {m.get('score')} | {m.get('time_seconds')}s |")

        content = "\n".join(lines)
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        return f"Exported detailed Markdown report to {filename}"
