"""
Master Game Engine Module.
Coordinates game state machine, rounds, scoring, cheats, AI turns, and mode-specific rules.
"""

import time
import random
import math
from enum import Enum
from typing import Dict, List, Any, Optional, Tuple

from .modes import GameMode, Difficulty, MODE_CONFIGS, DIFFICULTY_CONFIGS
from .hints import HintEngine, HintType, HINT_METADATA
from .ai_guesser import AIGuesser, BossAI
from .achievements import AchievementManager
from .stats import StatsAnalyzer
from .audio import SoundEngine
from .storage import StorageManager


class GameState(Enum):
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    WON = "won"
    LOST = "lost"
    PAUSED = "paused"


class RoundResult:
    def __init__(self, won: bool, message: str, is_game_over: bool = False, details: Optional[Dict[str, Any]] = None):
        self.won = won
        self.message = message
        self.is_game_over = is_game_over
        self.details = details or {}


class GameEngine:
    """Master state machine for the Number Guessing Suite."""

    def __init__(
        self,
        mode: GameMode = GameMode.CLASSIC,
        difficulty: Difficulty = Difficulty.MEDIUM,
        storage: Optional[StorageManager] = None,
        sound: Optional[SoundEngine] = None,
        custom_min: Optional[int] = None,
        custom_max: Optional[int] = None,
        custom_attempts: Optional[int] = None,
        custom_timer: Optional[int] = None,
        seed: Optional[int] = None
    ):
        self.mode = mode
        self.difficulty = difficulty
        self.storage = storage or StorageManager()
        self.sound = sound or SoundEngine()

        self.custom_min = custom_min
        self.custom_max = custom_max
        self.custom_attempts = custom_attempts
        self.custom_timer = custom_timer
        self.seed = seed

        self.state = GameState.NOT_STARTED
        self.answer: int = 0
        self.secret_code_str: str = ""  # For Bulls & Cows
        self.min_val: int = 1
        self.max_val: int = 100
        self.current_min: int = 1
        self.current_max: int = 100
        self.attempts_used: int = 0
        self.max_attempts: int = 8
        self.time_limit: int = 0
        self.start_time: float = 0.0
        self.end_time: float = 0.0
        self.elapsed_time: float = 0.0

        self.guess_history: List[Dict[str, Any]] = []
        self.hints_used_count: int = 0
        self.shield_active: bool = False
        self.god_mode: bool = False

        # Mode-specific states
        self.current_player: int = 1  # For 2-player or AI battle
        self.ai_guesser: Optional[AIGuesser] = None
        self.boss_ai: Optional[BossAI] = None
        self.boss_stage: int = 0
        self.streak_counter: int = 0

        self.newly_unlocked_achievements: List[Dict[str, Any]] = []

    def start_game(self):
        """Initializes game variables and starts round."""
        diff_cfg = DIFFICULTY_CONFIGS.get(self.difficulty, DIFFICULTY_CONFIGS[Difficulty.MEDIUM])

        # Configure Bounds
        self.min_val = self.custom_min if self.custom_min is not None else diff_cfg["min"]
        self.max_val = self.custom_max if self.custom_max is not None else diff_cfg["max"]
        self.current_min = self.min_val
        self.current_max = self.max_val

        # Configure Attempts & Timers
        self.max_attempts = self.custom_attempts if self.custom_attempts is not None else diff_cfg["max_attempts"]
        self.time_limit = self.custom_timer if self.custom_timer is not None else (
            diff_cfg["time_limit"] if self.mode == GameMode.TIME_ATTACK else 0
        )

        if self.mode == GameMode.BLINDFOLDED:
            self.max_attempts = 10

        # Seed RNG if requested or in Daily Challenge
        if self.mode == GameMode.DAILY_CHALLENGE:
            # Deterministic seed based on today's year-month-day
            t = time.localtime()
            daily_seed = t.tm_year * 10000 + t.tm_mon * 100 + t.tm_mday
            random.seed(daily_seed)
        elif self.seed is not None:
            random.seed(self.seed)

        # Generate Secret Number / Code
        if self.mode == GameMode.BULLS_AND_COWS:
            # Generate 4 unique digits
            digits = list("0123456789")
            random.shuffle(digits)
            if digits[0] == "0":
                digits[0], digits[1] = digits[1], digits[0]
            self.secret_code_str = "".join(digits[:4])
            self.answer = int(self.secret_code_str)
        else:
            self.answer = random.randint(self.min_val, self.max_val)

        # Reset session counters
        self.attempts_used = 0
        self.guess_history = []
        self.hints_used_count = 0
        self.shield_active = False
        self.god_mode = False
        self.newly_unlocked_achievements = []

        # Setup AI if duel mode or boss rush
        if self.mode == GameMode.AI_BATTLE:
            self.ai_guesser = AIGuesser(self.difficulty.value, self.min_val, self.max_val)
            self.current_player = 1
        elif self.mode == GameMode.BOSS_RUSH:
            boss_names = list(BossAI.BOSSES.keys())
            boss_name = boss_names[min(self.boss_stage, len(boss_names) - 1)]
            self.boss_ai = BossAI(boss_name, self.min_val, self.max_val)

        self.start_time = time.time()
        self.state = GameState.IN_PROGRESS

    def get_remaining_time(self) -> float:
        """Returns seconds left on timer, or 0 if unlimited."""
        if self.time_limit <= 0:
            return 0.0
        elapsed = time.time() - self.start_time
        remain = max(0.0, float(self.time_limit) - elapsed)
        return round(remain, 1)

    def is_time_expired(self) -> bool:
        """Checks if time limit has passed."""
        if self.time_limit > 0 and self.state == GameState.IN_PROGRESS:
            return (time.time() - self.start_time) >= self.time_limit
        return False

    def process_guess(self, guess_input: Any, player_id: int = 1) -> RoundResult:
        """Evaluates a user guess or cheat command."""
        if self.state != GameState.IN_PROGRESS:
            return RoundResult(False, "Game is not currently active.", True)

        # Check time expiry
        if self.is_time_expired():
            self.state = GameState.LOST
            self.end_time = time.time()
            self.elapsed_time = round(self.end_time - self.start_time, 2)
            self.sound.play_game_over()
            self._finalize_match(False)
            return RoundResult(False, f"⏰ Time is up! The correct answer was {self.answer}.", True, {"reason": "timeout"})

        # Handle string cheat commands
        if isinstance(guess_input, str):
            cmd = guess_input.strip().lower()
            if cmd in ("/reveal", "/cheat", "/show"):
                return RoundResult(False, f"🕵️ CHEAT: The secret number is {self.answer}!", False, {"cheat": True, "answer": self.answer})
            elif cmd in ("/addlives", "/heal"):
                self.max_attempts += 3
                return RoundResult(False, "❤️ CHEAT: +3 extra attempts granted!", False, {"cheat": True})
            elif cmd in ("/godmode", "/immortal"):
                self.god_mode = True
                return RoundResult(False, "⚡ CHEAT: God Mode activated! Attempts will not decrease.", False, {"cheat": True})
            elif cmd in ("/addcoins", "/rich"):
                p = self.storage.get_active_profile()
                p["coins"] = p.get("coins", 0) + 100
                self.storage.save()
                return RoundResult(False, "🪙 CHEAT: +100 virtual coins added!", False, {"cheat": True})

        # Process Bulls & Cows Mode
        if self.mode == GameMode.BULLS_AND_COWS:
            return self._process_bulls_and_cows(str(guess_input).strip())

        # Validate standard numeric guess
        try:
            guess = int(guess_input)
        except (ValueError, TypeError):
            return RoundResult(False, "Invalid guess! Please enter a valid whole number.", False)

        if guess < self.min_val or guess > self.max_val:
            return RoundResult(False, f"Out of bounds! Guess must be between {self.min_val} and {self.max_val}.", False)

        # Record attempt
        if not self.god_mode:
            self.attempts_used += 1

        # Check shield powerup
        shield_absorbed = False
        if guess != self.answer and self.shield_active:
            self.shield_active = False
            self.attempts_used = max(0, self.attempts_used - 1)
            shield_absorbed = True

        # Dynamic Range Squeeze bounds tightening
        if guess < self.answer:
            self.current_min = max(self.current_min, guess + 1)
        elif guess > self.answer:
            self.current_max = min(self.current_max, guess - 1)

        # Proximity Distance
        dist = abs(self.answer - guess)

        # Record into history
        history_entry = {
            "player": player_id,
            "guess": guess,
            "answer": self.answer,
            "turn": self.attempts_used,
            "time_offset": round(time.time() - self.start_time, 2),
            "distance": dist
        }

        # Check win condition
        if guess == self.answer:
            self.state = GameState.WON
            self.end_time = time.time()
            self.elapsed_time = round(self.end_time - self.start_time, 2)
            self.sound.play_correct()
            score_data = self._finalize_match(True)
            history_entry["result"] = "correct"
            self.guess_history.append(history_entry)
            msg = f"🎉 CORRECT! You guessed {self.answer} in {self.attempts_used} tries!"
            return RoundResult(True, msg, True, score_data)

        # Loss check
        attempts_left = max(0, self.max_attempts - self.attempts_used)
        if self.max_attempts > 0 and attempts_left <= 0 and not self.god_mode:
            self.state = GameState.LOST
            self.end_time = time.time()
            self.elapsed_time = round(self.end_time - self.start_time, 2)
            self.sound.play_game_over()
            self._finalize_match(False)
            history_entry["result"] = "game_over"
            self.guess_history.append(history_entry)
            msg = f"💀 GAME OVER! You've used all {self.max_attempts} attempts. The number was {self.answer}."
            return RoundResult(False, msg, True, {"reason": "attempts_exhausted", "answer": self.answer})

        self.sound.play_wrong()

        # Mode Specific Feedback Messages
        if self.mode == GameMode.WARM_COLD:
            if dist <= 3:
                feedback_msg = "🔥 BOILING HOT! (<3 away!)"
            elif dist <= 7:
                feedback_msg = "♨️ VERY WARM! (4-7 away)"
            elif dist <= 15:
                feedback_msg = "⛅ LUKEWARM (8-15 away)"
            elif dist <= 30:
                feedback_msg = "❄️ COLD (16-30 away)"
            else:
                feedback_msg = "🧊 FREEZING ICE COLD! (>30 away)"
            if guess < self.answer:
                feedback_msg += " (Target is Higher)"
            else:
                feedback_msg += " (Target is Lower)"
        elif self.mode == GameMode.BLINDFOLDED:
            if attempts_left <= 2:
                # Reveal clue near end
                feedback_msg = "📉 Too low! Try higher." if guess < self.answer else "📈 Too high! Try lower."
            else:
                feedback_msg = "❌ Incorrect! Keep deducing."
        else:
            feedback_msg = "📉 Too low! Try higher." if guess < self.answer else "📈 Too high! Try lower."

        if shield_absorbed:
            feedback_msg = "🛡️ Guardian Shield absorbed the life penalty! " + feedback_msg

        history_entry["feedback"] = feedback_msg
        self.guess_history.append(history_entry)

        return RoundResult(False, feedback_msg, False, {
            "attempts_used": self.attempts_used,
            "attempts_left": attempts_left,
            "current_min": self.current_min,
            "current_max": self.current_max,
            "distance": dist
        })

    def _process_bulls_and_cows(self, guess_str: str) -> RoundResult:
        """Processes a 4-digit guess for Bulls and Cows."""
        if len(guess_str) != 4 or not guess_str.isdigit():
            return RoundResult(False, "Please enter a valid 4-digit code (e.g. 1492).", False)

        self.attempts_used += 1
        bulls = 0
        cows = 0
        target = self.secret_code_str

        for i in range(4):
            if guess_str[i] == target[i]:
                bulls += 1
            elif guess_str[i] in target:
                cows += 1

        if bulls == 4:
            self.state = GameState.WON
            self.end_time = time.time()
            self.elapsed_time = round(self.end_time - self.start_time, 2)
            self.sound.play_correct()
            score_data = self._finalize_match(True)
            return RoundResult(True, f"🎉 CODE CRACKED! Bulls: 4! Code: {self.secret_code_str} in {self.attempts_used} tries!", True, score_data)

        attempts_left = max(0, self.max_attempts - self.attempts_used)
        if self.max_attempts > 0 and attempts_left <= 0:
            self.state = GameState.LOST
            self.end_time = time.time()
            self.elapsed_time = round(self.end_time - self.start_time, 2)
            self.sound.play_game_over()
            self._finalize_match(False)
            return RoundResult(False, f"💀 GAME OVER! You ran out of attempts. Code was {self.secret_code_str}.", True)

        msg = f"🐂 Bulls: {bulls} (Exact) | 🐄 Cows: {cows} (Misplaced)"
        return RoundResult(False, msg, False, {"bulls": bulls, "cows": cows, "attempts_left": attempts_left})

    def trigger_hint(self, hint_type: HintType) -> Tuple[bool, str, Dict[str, Any]]:
        """Buys and triggers a hint using virtual coins."""
        meta = HINT_METADATA.get(hint_type, {"name": "Hint", "cost": 10})
        profile = self.storage.get_active_profile()
        coins = profile.get("coins", 0)

        if coins < meta["cost"]:
            return False, f"❌ Not enough coins! (Requires {meta['cost']} coins, you have {coins})", {}

        # Deduct coins
        profile["coins"] = coins - meta["cost"]
        self.hints_used_count += 1
        self.sound.play_powerup()

        # Execute special powerups
        if hint_type == HintType.UNDO_GUESS:
            if self.attempts_used > 0:
                self.attempts_used -= 1
                self.storage.save()
                return True, "⏪ Time Rewind: 1 Attempt/Heart restored!", {"restored_attempts": 1}
            return True, "⏪ Time Rewind: No attempts spent yet.", {}

        if hint_type == HintType.TIME_FREEZE:
            self.time_limit += 15
            self.storage.save()
            return True, "⌛ Chronos Freeze: +15 bonus seconds added to timer!", {"extra_seconds": 15}

        if hint_type == HintType.SHIELD_LIFESAVER:
            self.shield_active = True
            self.storage.save()
            return True, "🛡️ Guardian Shield activated! Next wrong guess will not cost an attempt.", {"shield": True}

        # Calculate standard mathematical hint
        last_g = self.guess_history[-1]["guess"] if self.guess_history else None
        hint_text, extra = HintEngine.get_hint(hint_type, self.answer, self.current_min, self.current_max, last_g)

        if "new_min" in extra:
            self.current_min = extra["new_min"]
            self.current_max = extra["new_max"]
        if "squeezed_min" in extra:
            self.current_min = extra["squeezed_min"]
            self.current_max = extra["squeezed_max"]

        self.storage.save()
        return True, f"💡 [{meta['name']}]: {hint_text}", extra

    def make_ai_turn(self) -> Dict[str, Any]:
        """Calculates and executes AI's turn in AI Duel or Boss Rush."""
        if self.mode == GameMode.BOSS_RUSH and self.boss_ai:
            guess = self.boss_ai.make_guess()
            if guess == self.answer:
                taunt = self.boss_ai.data["defeat"]
                return {"boss_guess": guess, "won": True, "taunt": taunt, "name": self.boss_ai.name}
            else:
                feedback = "too_high" if guess > self.answer else "too_low"
                self.boss_ai.update_feedback(feedback)
                taunt = self.boss_ai.get_taunt()
                return {"boss_guess": guess, "won": False, "feedback": feedback, "taunt": taunt, "name": self.boss_ai.name}

        elif self.mode == GameMode.AI_BATTLE and self.ai_guesser:
            guess = self.ai_guesser.make_guess()
            if guess == self.answer:
                return {"ai_guess": guess, "won": True, "feedback": "correct"}
            else:
                feedback = "too_high" if guess > self.answer else "too_low"
                self.ai_guesser.update_feedback(feedback)
                return {"ai_guess": guess, "won": False, "feedback": feedback}

        return {}

    def _finalize_match(self, won: bool) -> Dict[str, Any]:
        """Calculates score, awards XP/Coins, checks achievements, and persists records."""
        diff_cfg = DIFFICULTY_CONFIGS.get(self.difficulty, DIFFICULTY_CONFIGS[Difficulty.MEDIUM])
        range_size = self.max_val - self.min_val + 1

        # Efficiency & Score Calculation
        eff_data = StatsAnalyzer.calculate_efficiency(self.attempts_used, range_size)
        base_score = 1000 if won else 0
        attempts_bonus = max(0, (self.max_attempts - self.attempts_used) * 100) if self.max_attempts > 0 else 0
        speed_bonus = max(0, int((30 - self.elapsed_time) * 20)) if (won and self.elapsed_time < 30) else 0
        hint_penalty = self.hints_used_count * 50

        total_score = max(0, base_score + attempts_bonus + speed_bonus - hint_penalty)

        # Rewards
        xp_gain = int(diff_cfg["base_xp"] * (total_score / 500.0 if total_score > 0 else 0.5))
        coin_gain = int(diff_cfg["base_coins"] * (1.5 if won else 0.2))

        # Check Achievements
        profile = self.storage.get_active_profile()
        unlocked = AchievementManager.check_match_achievements(
            profile_unlocked=profile.get("achievements", []),
            won=won,
            guesses=self.attempts_used,
            elapsed_seconds=self.elapsed_time,
            range_size=range_size,
            attempts_left=max(0, self.max_attempts - self.attempts_used),
            max_attempts=self.max_attempts,
            mode_name=self.mode.value,
            difficulty_name=self.difficulty.value,
            hints_used=self.hints_used_count,
            total_wins=profile.get("total_won", 0) + (1 if won else 0),
            current_streak=profile.get("current_streak", 0) + (1 if won else 0),
            total_coins=profile.get("coins", 0) + coin_gain
        )

        for ach in unlocked:
            profile.setdefault("achievements", []).append(ach["id"])
            xp_gain += ach.get("xp_reward", 0)
            coin_gain += ach.get("coin_reward", 0)
            self.newly_unlocked_achievements.append(ach)

        # Add XP and Coins to profile & check level up
        leveled_up, new_lvl, new_title = self.storage.add_xp_and_coins(xp_gain, coin_gain)
        if leveled_up:
            self.sound.play_level_up()

        # Match metadata record
        match_record = {
            "timestamp": int(time.time()),
            "mode": self.mode.value,
            "difficulty": self.difficulty.value,
            "won": won,
            "answer": self.answer,
            "guesses": self.attempts_used,
            "score": total_score,
            "time_seconds": self.elapsed_time,
            "hints_used": self.hints_used_count,
            "xp_earned": xp_gain,
            "coins_earned": coin_gain,
            "efficiency": eff_data
        }

        self.storage.record_match(match_record)

        # Store replay
        replay_record = {
            "timestamp": int(time.time()),
            "mode": self.mode.value,
            "difficulty": self.difficulty.value,
            "answer": self.answer,
            "history": self.guess_history,
            "won": won
        }
        self.storage.record_replay(replay_record)

        return {
            "score": total_score,
            "xp_gain": xp_gain,
            "coin_gain": coin_gain,
            "leveled_up": leveled_up,
            "new_level": new_lvl,
            "new_title": new_title,
            "efficiency": eff_data,
            "achievements": unlocked
        }
