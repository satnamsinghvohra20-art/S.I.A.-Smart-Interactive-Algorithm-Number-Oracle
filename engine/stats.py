"""
Statistics, Analytics & Graphing Engine.
Calculates search efficiency vs information theory bounds (log2 N), histograms, and match analytics.
"""

import math
from typing import List, Dict, Any


class StatsAnalyzer:
    """Computes advanced metrics on game performance."""

    @staticmethod
    def calculate_efficiency(guesses: int, range_size: int) -> Dict[str, Any]:
        """Compares user's guess count to theoretical optimal binary search."""
        if range_size <= 1:
            optimal = 1
        else:
            optimal = math.ceil(math.log2(range_size))

        # Efficiency ratio: 100% means matched optimal or better
        if guesses <= 0:
            efficiency_pct = 100.0
        else:
            efficiency_pct = round((optimal / guesses) * 100.0, 1)

        rating = "Godlike" if efficiency_pct >= 100 else (
            "Master" if efficiency_pct >= 85 else (
                "Great" if efficiency_pct >= 70 else (
                    "Decent" if efficiency_pct >= 50 else "Needs Improvement"
                )
            )
        )

        return {
            "optimal_guesses": optimal,
            "actual_guesses": guesses,
            "efficiency_percentage": efficiency_pct,
            "rating": rating,
            "bits_of_entropy": round(math.log2(range_size), 2) if range_size > 0 else 0
        }

    @staticmethod
    def generate_ascii_histogram(guess_history: List[int], max_width: int = 30) -> str:
        """Generates an ASCII bar histogram of past guess counts."""
        if not guess_history:
            return "No match history recorded yet."

        counts: Dict[int, int] = {}
        for g in guess_history:
            bucket = min(12, g)
            counts[bucket] = counts.get(bucket, 0) + 1

        max_freq = max(counts.values()) if counts else 1
        lines = ["--- Guess Count Distribution ---"]
        for b in range(1, 13):
            freq = counts.get(b, 0)
            bar_len = int((freq / max_freq) * max_width) if max_freq > 0 else 0
            label = f"{b:2d}" if b < 12 else "12+"
            bar = "■" * bar_len
            lines.append(f"  {label} tries | {bar} ({freq})")
        return "\n".join(lines)

    @staticmethod
    def calculate_player_summary(profile: Dict[str, Any]) -> Dict[str, Any]:
        """Calculates global summary stats for a player."""
        played = profile.get("total_played", 0)
        won = profile.get("total_won", 0)
        lost = played - won
        win_rate = round((won / played * 100.0), 1) if played > 0 else 0.0

        history = profile.get("match_history", [])
        guess_counts = [m["guesses"] for m in history if m.get("won", False)]
        avg_guesses = round(sum(guess_counts) / len(guess_counts), 2) if guess_counts else 0.0

        times = [m["time_seconds"] for m in history if m.get("won", False) and m.get("time_seconds", 0) > 0]
        avg_time = round(sum(times) / len(times), 2) if times else 0.0
        fastest_time = min(times) if times else 0.0

        return {
            "player_name": profile.get("name", "Player"),
            "level": profile.get("level", 1),
            "xp": profile.get("xp", 0),
            "coins": profile.get("coins", 100),
            "title": profile.get("title", "Novice Guesser"),
            "total_played": played,
            "total_won": won,
            "total_lost": lost,
            "win_rate_pct": win_rate,
            "current_streak": profile.get("current_streak", 0),
            "best_streak": profile.get("best_streak", 0),
            "average_guesses": avg_guesses,
            "average_time_sec": avg_time,
            "fastest_time_sec": fastest_time,
            "unlocked_achievements_count": len(profile.get("achievements", []))
        }
