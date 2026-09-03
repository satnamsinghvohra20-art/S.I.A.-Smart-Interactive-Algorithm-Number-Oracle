"""
Rich Interactive Terminal CLI Interface.
Implements colorful menus, animated match flows, statistics charts, and tutorial guides.
"""

import sys
import os
import time
import math
from typing import Optional, List, Dict, Any

from engine.game_engine import GameEngine, GameState
from engine.modes import GameMode, Difficulty, MODE_CONFIGS, DIFFICULTY_CONFIGS
from engine.hints import HintType, HINT_METADATA
from engine.storage import StorageManager
from engine.stats import StatsAnalyzer
from engine.achievements import ACHIEVEMENT_DEFINITIONS
from engine.localization import _, LocalizationManager, SUPPORTED_LANGUAGES
from engine.audio import SoundEngine
from engine.themes import ThemeManager, Colors, ASCII_TITLE, ASCII_TROPHY, ASCII_SKULL, ASCII_VICTORY
from engine.ai_guesser import AIGuesser, BossAI


class TerminalUI:
    """Master CLI Controller."""

    def __init__(self):
        self.storage = StorageManager()
        self.profile = self.storage.get_active_profile()

        settings = self.profile.get("settings", {})
        self.sound = SoundEngine(enabled=settings.get("sound", True), tts_enabled=settings.get("tts", False))
        self.theme = ThemeManager(default_theme=settings.get("theme", "cyberpunk"), colorblind=settings.get("colorblind", False))
        self.loc = LocalizationManager(default_lang=settings.get("language", "en"))

        self.selected_mode = GameMode.CLASSIC
        self.selected_difficulty = Difficulty.MEDIUM

    def clear(self):
        """Clears terminal screen."""
        os.system("cls" if os.name == "nt" else "clear")

    def print_banner(self):
        p = self.theme.get("primary")
        s = self.theme.get("secondary")
        r = Colors.RESET
        print(f"{p}{ASCII_TITLE}{r}")
        active = self.storage.get_active_profile()
        status_line = (
            f"👤 Player: {s}{active.get('name')}{r} | "
            f"⭐ Level: {s}{active.get('level')} ({active.get('title')}){r} | "
            f"🪙 Coins: {self.theme.get('accent')}{active.get('coins')}{r} | "
            f"🔥 Streak: {self.theme.get('danger')}{active.get('current_streak')}{r}"
        )
        print(status_line.center(80))
        print("─" * 80)

    def main_menu(self):
        """Main interaction loop."""
        while True:
            self.clear()
            self.print_banner()
            m = self.theme.get("primary")
            r = Colors.RESET

            print(f"\n{m}╔══════════════════════════════════════════════════════════════════════════════╗{r}")
            print(f"{m}║                               MAIN DASHBOARD                                 ║{r}")
            print(f"{m}╠══════════════════════════════════════════════════════════════════════════════╣{r}")
            print(f"{m}║{r}  1. 🎯 Play Current Mode [{self.theme.get('highlight')}{MODE_CONFIGS[self.selected_mode]['name']}{r}] ({self.theme.get('secondary')}{self.selected_difficulty.value.title()}{r})")
            print(f"{m}║{r}  2. 🎮 Select Game Mode (15 Modes Available)")
            print(f"{m}║{r}  3. ⚙️ Select Difficulty / Custom Bounds")
            print(f"{m}║{r}  4. 📊 Player Statistics, Histograms & Analytics")
            print(f"{m}║{r}  5. 🏆 Achievements & Badges Gallery")
            print(f"{m}║{r}  6. 👑 Global High Score Leaderboard")
            print(f"{m}║{r}  7. 📽️ Match Replay Theater")
            print(f"{m}║{r}  8. 💡 Math Strategy Guide & Binary Search Demo")
            print(f"{m}║{r}  9. 🔧 Settings, Themes & Profile Management")
            print(f"{m}║{r}  0. 🚪 Exit Suite")
            print(f"{m}╚══════════════════════════════════════════════════════════════════════════════╝{r}")

            choice = input(f"\n{self.theme.get('accent')}➤ Enter your selection (0-9): {r}").strip()
            if choice == "1":
                self.play_game_flow()
            elif choice == "2":
                self.select_mode_menu()
            elif choice == "3":
                self.select_difficulty_menu()
            elif choice == "4":
                self.show_statistics_menu()
            elif choice == "5":
                self.show_achievements_menu()
            elif choice == "6":
                self.show_leaderboard_menu()
            elif choice == "7":
                self.show_replays_menu()
            elif choice == "8":
                self.show_math_guide_menu()
            elif choice == "9":
                self.show_settings_menu()
            elif choice == "0":
                print(f"\n{self.theme.get('success')}Thank you for playing the Ultimate Number Guessing Suite! Goodbye! 👋{r}")
                break
            else:
                input("Invalid option. Press Enter to retry...")

    def select_mode_menu(self):
        """Mode selection submenu."""
        self.clear()
        self.print_banner()
        print(f"\n{self.theme.get('highlight')}=== SELECT GAME MODE ==={Colors.RESET}\n")

        modes_list = list(GameMode)
        for i, m in enumerate(modes_list, 1):
            cfg = MODE_CONFIGS[m]
            marker = "👉 " if m == self.selected_mode else "   "
            print(f"{marker}{i:2d}. {cfg['icon']} {cfg['name']:<30} - {self.theme.get('muted')}{cfg['desc']}{Colors.RESET}")

        print("\n 0. ↩ Back to Main Menu")
        choice = input(f"\n{self.theme.get('accent')}➤ Choose mode (1-{len(modes_list)}): {Colors.RESET}").strip()
        if choice.isdigit():
            idx = int(choice)
            if 1 <= idx <= len(modes_list):
                self.selected_mode = modes_list[idx - 1]
                print(f"{self.theme.get('success')}Selected Mode: {MODE_CONFIGS[self.selected_mode]['name']}{Colors.RESET}")
                time.sleep(0.8)

    def select_difficulty_menu(self):
        """Difficulty selection submenu."""
        self.clear()
        self.print_banner()
        print(f"\n{self.theme.get('highlight')}=== SELECT DIFFICULTY ==={Colors.RESET}\n")

        diffs = list(Difficulty)
        for i, d in enumerate(diffs, 1):
            cfg = DIFFICULTY_CONFIGS[d]
            marker = "👉 " if d == self.selected_difficulty else "   "
            print(f"{marker}{i:2d}. {cfg['name']:<18} - {self.theme.get('muted')}{cfg['desc']}{Colors.RESET}")

        print("\n 0. ↩ Back to Main Menu")
        choice = input(f"\n{self.theme.get('accent')}➤ Choose difficulty (1-{len(diffs)}): {Colors.RESET}").strip()
        if choice.isdigit():
            idx = int(choice)
            if 1 <= idx <= len(diffs):
                self.selected_difficulty = diffs[idx - 1]
                print(f"{self.theme.get('success')}Selected Difficulty: {self.selected_difficulty.value.title()}{Colors.RESET}")
                time.sleep(0.8)

    def play_game_flow(self):
        """Dispatches to appropriate mode game loop."""
        if self.selected_mode == GameMode.REVERSE:
            self._play_reverse_mode()
        elif self.selected_mode == GameMode.AI_BATTLE:
            self._play_ai_battle_mode()
        elif self.selected_mode == GameMode.LOCAL_2P:
            self._play_2player_mode()
        elif self.selected_mode == GameMode.BOSS_RUSH:
            self._play_boss_rush_mode()
        else:
            self._play_standard_mode()

    def _play_standard_mode(self):
        """Standard, Survival, Time Attack, Warm/Cold, Bulls&Cows game loop."""
        engine = GameEngine(
            mode=self.selected_mode,
            difficulty=self.selected_difficulty,
            storage=self.storage,
            sound=self.sound
        )
        engine.start_game()

        r = Colors.RESET
        p = self.theme.get("primary")
        s = self.theme.get("secondary")
        acc = self.theme.get("accent")

        while engine.state == GameState.IN_PROGRESS:
            self.clear()
            self.print_banner()
            mode_name = MODE_CONFIGS[self.selected_mode]["name"]
            print(f"{self.theme.get('highlight')}🎮 CURRENT MATCH: {mode_name} ({self.selected_difficulty.value.title()}){r}")

            # Draw Range & Attempts Status
            if self.selected_mode == GameMode.BULLS_AND_COWS:
                print(f"🎯 Target: Secret 4-digit code (Unique digits 0-9)")
            else:
                print(f"🎯 Secret Range: [{p}{engine.current_min}{r} ... {p}{engine.current_max}{r}]")

            # Hearts / Attempts indicator
            if engine.max_attempts > 0:
                remain = max(0, engine.max_attempts - engine.attempts_used)
                hearts = "❤️ " * remain + "🖤 " * engine.attempts_used
                print(f"Lives: {hearts} ({remain}/{engine.max_attempts} left)")

            # Timer indicator for Time Attack
            if engine.time_limit > 0:
                time_left = engine.get_remaining_time()
                time_bar = self.theme.progress_bar(int(time_left), engine.time_limit, length=15, prefix="⏱️ Time:")
                print(time_bar)

            # Display recent guess history table
            if engine.guess_history:
                print(f"\n{self.theme.get('muted')}Recent Guesses:{r}")
                for item in engine.guess_history[-5:]:
                    g = item.get("guess")
                    fb = item.get("feedback", "")
                    dist = item.get("distance", "")
                    print(f"  • Guess: {acc}{g}{r} ➔ {fb}")

            print("\n💡 Commands: Type a number to guess | 'hint' for Clues Store | 'exit' to Quit | '/reveal' Cheat")
            user_input = input(f"\n{acc}➤ Enter your guess: {r}").strip()

            if user_input.lower() == "exit":
                break

            if user_input.lower() == "hint":
                self._open_hints_shop(engine)
                continue

            result = engine.process_guess(user_input)

            if result.is_game_over:
                self.clear()
                self.print_banner()
                if result.won:
                    print(f"\n{self.theme.get('success')}{ASCII_VICTORY}{r}")
                    print(f"\n{self.theme.get('success')}{result.message}{r}")
                    d = result.details
                    print(f"\n🏆 Final Score: {acc}{d.get('score', 0)}{r}")
                    print(f"⭐ XP Gained: +{d.get('xp_gain', 0)} | 🪙 Coins: +{d.get('coin_gain', 0)}")
                    if d.get("leveled_up"):
                        print(f"\n🌟 {self.theme.get('accent')}LEVEL UP! Reached Level {d.get('new_level')} ({d.get('new_title')})!{r}")

                    ach_list = d.get("achievements", [])
                    if ach_list:
                        print(f"\n{self.theme.get('highlight')}🏆 NEW ACHIEVEMENTS UNLOCKED:{r}")
                        for ach in ach_list:
                            print(f"  • {ach['name']} - {ach['desc']}")
                else:
                    print(f"\n{self.theme.get('danger')}{ASCII_SKULL}{r}")
                    print(f"\n{self.theme.get('danger')}{result.message}{r}")

                input("\nPress Enter to return to main menu...")
                break
            else:
                print(f"\n➔ {result.message}")
                time.sleep(0.7)

    def _open_hints_shop(self, engine: GameEngine):
        """Interactive hint powerup store."""
        while True:
            self.clear()
            self.print_banner()
            p = self.theme.get("primary")
            r = Colors.RESET
            prof = self.storage.get_active_profile()
            print(f"\n{self.theme.get('highlight')}=== 💡 HINTS & POWER-UPS STORE ==={r}")
            print(f"Your Wallet: 🪙 {self.theme.get('accent')}{prof.get('coins', 0)} Coins{r}\n")

            hints_list = list(HintType)
            for i, ht in enumerate(hints_list, 1):
                meta = HINT_METADATA[ht]
                afford = f"{self.theme.get('success')}[Affordable]{r}" if prof.get("coins", 0) >= meta["cost"] else f"{self.theme.get('danger')}[Need Coins]{r}"
                print(f" {i:2d}. {meta['name']:<25} 🪙 {meta['cost']:2d} coins {afford} - {self.theme.get('muted')}{meta['desc']}{r}")

            print("\n  0. ↩ Back to Match")
            choice = input(f"\n{self.theme.get('accent')}➤ Buy hint (1-{len(hints_list)}): {r}").strip()

            if choice == "0" or not choice:
                break
            if choice.isdigit():
                idx = int(choice)
                if 1 <= idx <= len(hints_list):
                    ht = hints_list[idx - 1]
                    success, msg, _ = engine.trigger_hint(ht)
                    print(f"\n{msg}")
                    input("\nPress Enter to continue...")
                    if success:
                        break

    def _play_reverse_mode(self):
        """Reverse game loop where AI deduces user's secret number."""
        self.clear()
        self.print_banner()
        diff_cfg = DIFFICULTY_CONFIGS[self.selected_difficulty]
        min_v, max_v = diff_cfg["min"], diff_cfg["max"]
        r = Colors.RESET

        print(f"\n{self.theme.get('highlight')}🤖 REVERSE MODE: AI GUESSER{r}")
        print(f"Think of a secret number between {min_v} and {max_v} in your mind.")
        input("Press Enter when you have chosen your number...")

        ai = AIGuesser(self.selected_difficulty.value, min_v, max_v)
        guesses = 0

        while True:
            guess = ai.make_guess()
            guesses += 1
            print(f"\n🤖 AI's Guess #{guesses}: {self.theme.get('accent')}{guess}{r}")
            resp = input("Is this (c)orrect, (h)igher than your number, or (l)ower? [c/h/l]: ").strip().lower()

            if resp == "c":
                print(f"\n🎉 {self.theme.get('success')}AI found your secret number in {guesses} guesses!{r}")
                self.sound.play_correct()
                break
            elif resp == "h":
                ai.update_feedback("too_high")
            elif resp == "l":
                ai.update_feedback("too_low")
            else:
                print("Please enter 'c', 'h', or 'l'.")

        input("\nPress Enter to return to main menu...")

    def _play_ai_battle_mode(self):
        """Turn-based duel vs AI."""
        engine = GameEngine(mode=GameMode.AI_BATTLE, difficulty=self.selected_difficulty, storage=self.storage, sound=self.sound)
        engine.start_game()
        r = Colors.RESET
        acc = self.theme.get("accent")

        while engine.state == GameState.IN_PROGRESS:
            self.clear()
            self.print_banner()
            print(f"\n{self.theme.get('highlight')}⚔️ AI DUEL BATTLE ({self.selected_difficulty.value.title()}){r}")
            print(f"Range: [{engine.current_min} ... {engine.current_max}] | Turn: {engine.attempts_used + 1}\n")

            # Player turn
            p_guess = input(f"{acc}👤 Your turn! Enter your guess: {r}").strip()
            res = engine.process_guess(p_guess)
            if res.is_game_over:
                if res.won:
                    print(f"\n👑 {self.theme.get('success')}YOU WON THE DUEL! You defeated the AI!{r}")
                else:
                    print(f"\n💀 {self.theme.get('danger')}Duel ended. {res.message}{r}")
                input("\nPress Enter to finish...")
                break

            print(f"👤 You: {res.message}")
            time.sleep(0.8)

            # AI turn
            print(f"\n🤖 AI is thinking...")
            time.sleep(1.0)
            ai_data = engine.make_ai_turn()
            ai_g = ai_data.get("ai_guess")
            print(f"🤖 AI guessed: {acc}{ai_g}{r}")

            if ai_data.get("won"):
                print(f"\n🤖 {self.theme.get('danger')}AI GUESSED CORRECTLY FIRST! The AI wins the duel!{r}")
                self.sound.play_game_over()
                input("\nPress Enter to finish...")
                break
            else:
                fb = "Too High!" if ai_data.get("feedback") == "too_high" else "Too Low!"
                print(f"🤖 AI Feedback: {fb}")
                time.sleep(1.2)

    def _play_2player_mode(self):
        """Pass & play 2 player duel."""
        engine = GameEngine(mode=GameMode.LOCAL_2P, difficulty=self.selected_difficulty, storage=self.storage, sound=self.sound)
        engine.start_game()
        r = Colors.RESET
        current_p = 1

        while engine.state == GameState.IN_PROGRESS:
            self.clear()
            self.print_banner()
            print(f"\n{self.theme.get('highlight')}👥 PASS & PLAY 2-PLAYER DUEL{r}")
            print(f"Range: [{engine.current_min} ... {engine.current_max}]")
            p_color = self.theme.get("primary") if current_p == 1 else self.theme.get("secondary")
            print(f"\n👉 {p_color}Player {current_p}'s Turn!{r}")

            guess_str = input(f"Enter Player {current_p} Guess: ").strip()
            res = engine.process_guess(guess_str, player_id=current_p)

            if res.is_game_over and res.won:
                print(f"\n🎉 {self.theme.get('success')}VICTORY! Player {current_p} guessed the number {engine.answer}!{r}")
                self.sound.play_correct()
                input("\nPress Enter to finish...")
                break
            else:
                print(f"➔ {res.message}")
                current_p = 2 if current_p == 1 else 1
                time.sleep(1.0)

    def _play_boss_rush_mode(self):
        """Boss Rush gauntlet."""
        boss_names = list(BossAI.BOSSES.keys())
        for stage_idx, b_name in enumerate(boss_names):
            engine = GameEngine(mode=GameMode.BOSS_RUSH, difficulty=self.selected_difficulty, storage=self.storage, sound=self.sound)
            engine.boss_stage = stage_idx
            engine.start_game()

            boss = engine.boss_ai
            r = Colors.RESET

            self.clear()
            self.print_banner()
            print(f"\n{self.theme.get('danger')}⚔️ BOSS STAGE {stage_idx + 1}/5: {boss.data['title']} ⚔️{r}")
            print(f"Style: {boss.data['style']}")
            print(f"Taunt: \"{boss.get_taunt()}\"")
            input("\nPress Enter to start battle...")

            stage_cleared = False
            while engine.state == GameState.IN_PROGRESS:
                self.clear()
                self.print_banner()
                print(f"{self.theme.get('danger')}👾 Fighting: {boss.name}{r} | Range: [{engine.current_min} ... {engine.current_max}]")
                user_g = input("\n👤 Your Guess: ").strip()
                res = engine.process_guess(user_g)
                if res.is_game_over and res.won:
                    print(f"\n👑 {self.theme.get('success')}STAGE {stage_idx+1} CLEARED! You defeated {boss.name}!{r}")
                    self.sound.play_correct()
                    stage_cleared = True
                    time.sleep(1.5)
                    break
                elif res.is_game_over:
                    print(f"\n💀 {self.theme.get('danger')}DEFEATED BY {boss.name}! Game Over.{r}")
                    input("Press Enter to return...")
                    return

                print(f"➔ {res.message}")
                time.sleep(0.5)

                # Boss turn
                boss_data = engine.make_ai_turn()
                print(f"\n👾 {boss.name} guessed: {boss_data.get('boss_guess')}")
                if boss_data.get("won"):
                    print(f"\n💀 {boss.name} guessed the number first! You lost the gauntlet.")
                    input("Press Enter to return...")
                    return
                print(f"💬 {boss.name}: \"{boss_data.get('taunt')}\"")
                time.sleep(1.2)

        print(f"\n🏆 {self.theme.get('highlight')}CONGRATULATIONS! You completed all 5 Boss Rush stages!{r}")
        input("\nPress Enter to return...")

    def show_statistics_menu(self):
        """Displays player analytics & histograms."""
        self.clear()
        self.print_banner()
        prof = self.storage.get_active_profile()
        summary = StatsAnalyzer.calculate_player_summary(prof)
        r = Colors.RESET
        p = self.theme.get("primary")
        acc = self.theme.get("accent")

        print(f"\n{self.theme.get('highlight')}=== 📊 PLAYER STATISTICS & ANALYTICS ==={r}\n")
        print(f"• Total Matches Played: {p}{summary['total_played']}{r} (Won: {summary['total_won']}, Lost: {summary['total_lost']})")
        print(f"• Win Rate: {self.theme.get('success')}{summary['win_rate_pct']}%{r}")
        print(f"• Current Streak: {summary['current_streak']} | Best Streak Record: {summary['best_streak']}")
        print(f"• Average Guesses per Win: {acc}{summary['average_guesses']}{r}")
        print(f"• Fastest Speedrun Win: {acc}{summary['fastest_time_sec']}s{r}")

        # Histogram
        history = prof.get("match_history", [])
        guess_counts = [m["guesses"] for m in history if m.get("won")]
        print(f"\n{StatsAnalyzer.generate_ascii_histogram(guess_counts)}")

        print("\nOptions: [1] Export to CSV | [2] Export Markdown Report | [0] Back")
        c = input(f"\n{acc}➤ Enter choice: {r}").strip()
        if c == "1":
            msg = self.storage.export_csv()
            print(f"\n{self.theme.get('success')}{msg}{r}")
            input("Press Enter...")
        elif c == "2":
            msg = self.storage.export_markdown_report()
            print(f"\n{self.theme.get('success')}{msg}{r}")
            input("Press Enter...")

    def show_achievements_menu(self):
        """Displays achievement badges."""
        self.clear()
        self.print_banner()
        prof = self.storage.get_active_profile()
        unlocked_ids = set(prof.get("achievements", []))
        r = Colors.RESET

        print(f"\n{self.theme.get('highlight')}=== 🏆 ACHIEVEMENTS & BADGES ({len(unlocked_ids)}/{len(ACHIEVEMENT_DEFINITIONS)} Unlocked) ==={r}\n")
        for ach_id, data in ACHIEVEMENT_DEFINITIONS.items():
            is_unlocked = ach_id in unlocked_ids
            status = f"{self.theme.get('success')}✔ UNLOCKED{r}" if is_unlocked else f"{self.theme.get('muted')}🔒 LOCKED{r}"
            print(f" {data['icon']} {data['name']:<25} {status}")
            print(f"    {self.theme.get('muted')}{data['desc']} (Reward: +{data['xp_reward']} XP, +{data['coin_reward']} Coins){r}\n")

        input("Press Enter to return to main menu...")

    def show_leaderboard_menu(self):
        """Displays top high scores."""
        self.clear()
        self.print_banner()
        board = self.storage.data.get("leaderboard", [])
        r = Colors.RESET

        print(f"\n{self.theme.get('highlight')}=== 👑 GLOBAL HIGH SCORE LEADERBOARD ==={r}\n")
        if not board:
            print("No high scores recorded yet! Play a match to set a new record.")
        else:
            print(f" {'Rank':<5} {'Player':<16} {'Mode':<14} {'Difficulty':<10} {'Guesses':<8} {'Score':<8} {'Time':<6}")
            print("─" * 72)
            for i, row in enumerate(board[:15], 1):
                print(f" #{i:<4} {row['player']:<16} {row['mode']:<14} {row['difficulty']:<10} {row['guesses']:<8} {row['score']:<8} {row['time_sec']}s")

        input("\nPress Enter to return to main menu...")

    def show_replays_menu(self):
        """Interactive replay theater."""
        self.clear()
        self.print_banner()
        replays = self.storage.data.get("replays", [])
        r = Colors.RESET

        print(f"\n{self.theme.get('highlight')}=== 📽️ MATCH REPLAY THEATER ==={r}\n")
        if not replays:
            print("No replays recorded yet. Play a match first!")
            input("\nPress Enter to return...")
            return

        for i, rep in enumerate(replays[:10], 1):
            res = "Won" if rep.get("won") else "Lost"
            print(f"  {i}. {rep.get('mode')} ({rep.get('difficulty')}) - Secret: {rep.get('answer')} [{res}] ({len(rep.get('history', []))} steps)")

        c = input(f"\n{self.theme.get('accent')}➤ Select replay to watch (1-{min(10, len(replays))}) or 0 to back: {r}").strip()
        if c.isdigit() and 1 <= int(c) <= len(replays):
            target = replays[int(c) - 1]
            print(f"\n--- Replaying match (Secret: {target.get('answer')}) ---")
            for step in target.get("history", []):
                print(f"  Step #{step.get('turn', 1)}: Guessed {step.get('guess')} ➔ {step.get('feedback', '')}")
                time.sleep(0.6)
            print("\nReplay finished!")
            input("Press Enter...")

    def show_math_guide_menu(self):
        """Interactive math strategy guide."""
        self.clear()
        self.print_banner()
        r = Colors.RESET
        print(f"\n{self.theme.get('highlight')}=== 💡 MATHEMATICAL STRATEGY GUIDE ==={r}\n")
        print("Binary Search is mathematically optimal for standard high/low guessing.")
        print("For range [1, N], you can ALWAYS find the answer in at most ⌈log₂(N)⌉ steps.")
        print("\nTheoretical step limits:")
        print("  • Range 1 to 50:    ⌈log₂(50)⌉    = 6 guesses")
        print("  • Range 1 to 100:   ⌈log₂(100)⌉   = 7 guesses")
        print("  • Range 1 to 500:   ⌈log₂(500)⌉   = 9 guesses")
        print("  • Range 1 to 1,000: ⌈log₂(1000)⌉  = 10 guesses")
        print("  • Range 1 to 10,000:⌈log₂(10000)⌉ = 14 guesses")

        print("\nStrategy: Always pick the exact midpoint: (Min + Max) // 2.")
        input("\nPress Enter to return to main menu...")

    def show_settings_menu(self):
        """Settings & Profiles management."""
        while True:
            self.clear()
            self.print_banner()
            prof = self.storage.get_active_profile()
            settings = prof.setdefault("settings", {})
            r = Colors.RESET

            print(f"\n{self.theme.get('highlight')}=== 🔧 SETTINGS & PROFILE MANAGEMENT ==={r}\n")
            print(f" 1. Active Profile: {self.theme.get('accent')}{prof.get('name')}{r}")
            print(f" 2. Switch / Create Profile")
            print(f" 3. Theme: {self.theme.get('primary')}{self.theme.theme_name.title()}{r}")
            print(f" 4. Sound FX: {'🔊 ON' if self.sound.enabled else '🔇 OFF'}")
            print(f" 5. Colorblind Mode: {'✔ ENABLED' if self.theme.colorblind else '✖ DISABLED'}")
            print(f" 6. Language: {SUPPORTED_LANGUAGES.get(self.loc.current_lang, 'English')}")
            print("\n 0. ↩ Back to Main Menu")

            choice = input(f"\n{self.theme.get('accent')}➤ Enter option: {r}").strip()
            if choice == "0":
                break
            elif choice == "1":
                new_name = input("Enter new profile display name: ").strip()
                if new_name:
                    prof["name"] = new_name
                    self.storage.save()
            elif choice == "2":
                self._manage_profiles_flow()
            elif choice == "3":
                themes = ["cyberpunk", "matrix", "dracula", "synthwave", "forest", "amber"]
                print(f"Available: {', '.join(themes)}")
                th = input("Choose theme: ").strip().lower()
                if self.theme.set_theme(th):
                    settings["theme"] = th
                    self.storage.save()
            elif choice == "4":
                self.sound.enabled = not self.sound.enabled
                settings["sound"] = self.sound.enabled
                self.storage.save()
            elif choice == "5":
                cb = self.theme.toggle_colorblind()
                settings["colorblind"] = cb
                self.storage.save()
            elif choice == "6":
                print("Supported: " + ", ".join([f"{k} ({v})" for k, v in SUPPORTED_LANGUAGES.items()]))
                l_code = input("Enter language code: ").strip().lower()
                if self.loc.set_language(l_code):
                    settings["language"] = l_code
                    self.storage.save()

    def _manage_profiles_flow(self):
        """Profile switcher & creator."""
        print("\nExisting Profiles:")
        for p in self.storage.list_profiles():
            print(f"  • {p['name']} (Level {p['level']}) [ID: {p['id']}]")
        name = input("\nEnter profile name to switch or create: ").strip()
        if name:
            self.storage.create_profile(name)
            self.profile = self.storage.get_active_profile()
            print(f"Switched to profile {name}!")
            time.sleep(0.8)
