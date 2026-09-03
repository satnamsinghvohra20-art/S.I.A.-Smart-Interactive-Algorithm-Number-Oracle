"""
Desktop Graphical User Interface (Tkinter Modern Dark Application).
Features live visual range gauge, virtual numpad, tabs, sound triggers, and stats cards.
"""

import sys
import tkinter as tk
from tkinter import ttk, messagebox
import time
from typing import Optional

from engine.game_engine import GameEngine, GameState
from engine.modes import GameMode, Difficulty, MODE_CONFIGS, DIFFICULTY_CONFIGS
from engine.hints import HintType, HINT_METADATA
from engine.storage import StorageManager
from engine.stats import StatsAnalyzer
from engine.achievements import ACHIEVEMENT_DEFINITIONS
from engine.audio import SoundEngine


class DesktopApp:
    """Tkinter Desktop UI Application."""

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("🎮 Ultimate Number Guessing Suite")
        self.root.geometry("900x700")
        self.root.minsize(800, 600)
        self.root.configure(bg="#12141d")

        self.storage = StorageManager()
        self.sound = SoundEngine()
        self.engine = GameEngine(
            mode=GameMode.CLASSIC,
            difficulty=Difficulty.MEDIUM,
            storage=self.storage,
            sound=self.sound
        )

        self._setup_styles()
        self._build_ui()
        self._update_profile_bar()
        self.start_new_match()

    def _setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        # Configure Notebook Tabs
        style.configure("TNotebook", background="#12141d", borderwidth=0)
        style.configure("TNotebook.Tab", background="#1e2230", foreground="#94a3b8", padding=[15, 8], font=("Segoe UI", 10, "bold"))
        style.map("TNotebook.Tab", background=[("selected", "#38bdf8")], foreground=[("selected", "#0f172a")])

        # Configure Progress Bar
        style.configure("Custom.Horizontal.TProgressbar", troughcolor="#1e2230", background="#38bdf8", thickness=12)

    def _build_ui(self):
        # 1. Top Header Profile Bar
        self.header_frame = tk.Frame(self.root, bg="#1e2230", height=60)
        self.header_frame.pack(fill="x", padx=10, pady=(10, 5))

        self.lbl_profile_info = tk.Label(
            self.header_frame,
            text="👤 Player: Guest | ⭐ Level 1 | 🪙 Coins: 100 | 🔥 Streak: 0",
            font=("Segoe UI", 11, "bold"),
            bg="#1e2230",
            fg="#f8fafc"
        )
        self.lbl_profile_info.pack(side="left", padx=15, pady=12)

        self.btn_toggle_sound = tk.Button(
            self.header_frame,
            text="🔊 Sound: ON",
            command=self._toggle_sound,
            bg="#334155",
            fg="#f8fafc",
            relief="flat",
            font=("Segoe UI", 9, "bold"),
            padx=10
        )
        self.btn_toggle_sound.pack(side="right", padx=15, pady=12)

        # 2. Main Tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=5)

        self.tab_game = tk.Frame(self.notebook, bg="#0f172a")
        self.tab_modes = tk.Frame(self.notebook, bg="#0f172a")
        self.tab_stats = tk.Frame(self.notebook, bg="#0f172a")
        self.tab_achievements = tk.Frame(self.notebook, bg="#0f172a")
        self.tab_leaderboard = tk.Frame(self.notebook, bg="#0f172a")

        self.notebook.add(self.tab_game, text="🎯 Game Arena")
        self.notebook.add(self.tab_modes, text="🎮 Modes & Difficulty")
        self.notebook.add(self.tab_stats, text="📊 Statistics & Graphs")
        self.notebook.add(self.tab_achievements, text="🏆 Achievements")
        self.notebook.add(self.tab_leaderboard, text="👑 High Scores")

        self._build_game_tab()
        self._build_modes_tab()
        self._build_stats_tab()
        self._build_achievements_tab()
        self._build_leaderboard_tab()

    def _build_game_tab(self):
        container = tk.Frame(self.tab_game, bg="#0f172a")
        container.pack(fill="both", expand=True, padx=20, pady=15)

        # Status Top Card
        top_card = tk.Frame(container, bg="#1e293b", bd=1, relief="solid")
        top_card.pack(fill="x", pady=(0, 10), ipady=8)

        self.lbl_mode_title = tk.Label(top_card, text="CLASSIC MODE (MEDIUM)", font=("Segoe UI", 14, "bold"), fg="#38bdf8", bg="#1e293b")
        self.lbl_mode_title.pack()

        self.lbl_range_bounds = tk.Label(top_card, text="Current Range: [ 1 ... 100 ]", font=("Segoe UI", 12), fg="#94a3b8", bg="#1e293b")
        self.lbl_range_bounds.pack(pady=3)

        self.lbl_lives_hearts = tk.Label(top_card, text="Lives: ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ ❤️ (8 left)", font=("Segoe UI", 12), fg="#f43f5e", bg="#1e293b")
        self.lbl_lives_hearts.pack(pady=2)

        # Center Action Panel
        action_frame = tk.Frame(container, bg="#0f172a")
        action_frame.pack(fill="x", pady=10)

        self.entry_guess = tk.Entry(action_frame, font=("Segoe UI", 20, "bold"), justify="center", bg="#1e2230", fg="#38bdf8", insertbackground="#38bdf8", width=12)
        self.entry_guess.pack(side="left", padx=(50, 10))
        self.entry_guess.bind("<Return>", lambda e: self.submit_guess())

        self.btn_submit = tk.Button(action_frame, text="GUESS ➤", font=("Segoe UI", 12, "bold"), bg="#38bdf8", fg="#0f172a", relief="flat", padx=20, pady=6, command=self.submit_guess)
        self.btn_submit.pack(side="left", padx=5)

        self.btn_hint_shop = tk.Button(action_frame, text="💡 Buy Hint", font=("Segoe UI", 11, "bold"), bg="#f59e0b", fg="#0f172a", relief="flat", padx=15, pady=6, command=self._popup_hints)
        self.btn_hint_shop.pack(side="left", padx=5)

        self.btn_new_game = tk.Button(action_frame, text="🔄 New Game", font=("Segoe UI", 11, "bold"), bg="#10b981", fg="#0f172a", relief="flat", padx=15, pady=6, command=self.start_new_match)
        self.btn_new_game.pack(side="left", padx=5)

        # Feedback & History Log
        self.lbl_feedback = tk.Label(container, text="Enter your first guess above!", font=("Segoe UI", 13, "bold"), fg="#e2e8f0", bg="#0f172a")
        self.lbl_feedback.pack(pady=8)

        log_frame = tk.Frame(container, bg="#1e293b")
        log_frame.pack(fill="both", expand=True, pady=5)

        self.history_listbox = tk.Listbox(log_frame, font=("Consolas", 11), bg="#1e293b", fg="#cbd5e1", selectbackground="#38bdf8", selectforeground="#0f172a", bd=0)
        self.history_listbox.pack(fill="both", expand=True, padx=10, pady=10)

    def _build_modes_tab(self):
        lbl = tk.Label(self.tab_modes, text="Select Game Mode & Difficulty Preset", font=("Segoe UI", 14, "bold"), fg="#38bdf8", bg="#0f172a")
        lbl.pack(pady=15)

        modes_frame = tk.Frame(self.tab_modes, bg="#0f172a")
        modes_frame.pack(fill="both", expand=True, padx=20)

        # Mode Buttons Grid
        for i, m in enumerate(list(GameMode)):
            cfg = MODE_CONFIGS[m]
            btn = tk.Button(
                modes_frame,
                text=f"{cfg['icon']} {cfg['name']}",
                font=("Segoe UI", 10, "bold"),
                bg="#1e293b",
                fg="#f8fafc",
                relief="flat",
                pady=8,
                command=lambda mode=m: self._change_mode(mode)
            )
            btn.grid(row=i // 3, column=i % 3, padx=6, pady=6, sticky="nsew")

        for c in range(3):
            modes_frame.grid_columnconfigure(c, weight=1)

    def _build_stats_tab(self):
        self.stats_text = tk.Text(self.tab_stats, font=("Consolas", 12), bg="#1e293b", fg="#e2e8f0", bd=0, padx=20, pady=20)
        self.stats_text.pack(fill="both", expand=True, padx=20, pady=20)

    def _build_achievements_tab(self):
        self.ach_listbox = tk.Listbox(self.tab_achievements, font=("Segoe UI", 11), bg="#1e293b", fg="#f8fafc", bd=0, padx=15, pady=15)
        self.ach_listbox.pack(fill="both", expand=True, padx=20, pady=20)

    def _build_leaderboard_tab(self):
        self.lead_listbox = tk.Listbox(self.tab_leaderboard, font=("Consolas", 11), bg="#1e293b", fg="#38bdf8", bd=0, padx=15, pady=15)
        self.lead_listbox.pack(fill="both", expand=True, padx=20, pady=20)

    def _change_mode(self, mode: GameMode):
        self.engine.mode = mode
        self.notebook.select(self.tab_game)
        self.start_new_match()

    def start_new_match(self):
        self.engine.start_game()
        self.lbl_mode_title.config(text=f"{MODE_CONFIGS[self.engine.mode]['name'].upper()} ({self.engine.difficulty.value.upper()})")
        self.lbl_range_bounds.config(text=f"Current Range: [ {self.engine.current_min} ... {self.engine.current_max} ]")
        self._update_lives_label()
        self.lbl_feedback.config(text="Game started! Enter your guess.", fg="#38bdf8")
        self.history_listbox.delete(0, tk.END)
        self.entry_guess.delete(0, tk.END)
        self.entry_guess.focus()
        self._refresh_all_tabs()

    def _update_lives_label(self):
        remain = max(0, self.engine.max_attempts - self.engine.attempts_used)
        hearts = "❤️ " * remain + "🖤 " * self.engine.attempts_used
        self.lbl_lives_hearts.config(text=f"Lives: {hearts} ({remain} left)")

    def _update_profile_bar(self):
        p = self.storage.get_active_profile()
        self.lbl_profile_info.config(
            text=f"👤 {p.get('name')} | ⭐ Level {p.get('level')} ({p.get('title')}) | 🪙 Coins: {p.get('coins')} | 🔥 Streak: {p.get('current_streak')}"
        )

    def submit_guess(self):
        val = self.entry_guess.get().strip()
        if not val:
            return

        res = self.engine.process_guess(val)
        self.entry_guess.delete(0, tk.END)

        if res.is_game_over:
            if res.won:
                self.lbl_feedback.config(text=res.message, fg="#10b981")
                messagebox.showinfo("🎉 VICTORY!", f"{res.message}\nScore: {res.details.get('score', 0)}")
            else:
                self.lbl_feedback.config(text=res.message, fg="#ef4444")
                messagebox.showwarning("💀 GAME OVER", res.message)
            self._update_profile_bar()
            self._refresh_all_tabs()
        else:
            self.lbl_feedback.config(text=res.message, fg="#38bdf8")

        self.lbl_range_bounds.config(text=f"Current Range: [ {self.engine.current_min} ... {self.engine.current_max} ]")
        self._update_lives_label()

        # Update History Box
        if self.engine.guess_history:
            last = self.engine.guess_history[-1]
            txt = f"#{last['turn']} | Guess: {last['guess']} ➔ {last.get('feedback', '')}"
            self.history_listbox.insert(0, txt)

    def _popup_hints(self):
        top = tk.Toplevel(self.root)
        top.title("💡 Hints & Power-ups Shop")
        top.geometry("450x400")
        top.configure(bg="#1e2230")

        prof = self.storage.get_active_profile()
        tk.Label(top, text=f"Your Balance: 🪙 {prof.get('coins', 0)} Coins", font=("Segoe UI", 12, "bold"), fg="#f59e0b", bg="#1e2230").pack(pady=10)

        for ht in list(HintType):
            meta = HINT_METADATA[ht]
            btn = tk.Button(
                top,
                text=f"{meta['name']} (🪙 {meta['cost']})",
                font=("Segoe UI", 10),
                bg="#334155",
                fg="#f8fafc",
                command=lambda t=ht: self._buy_hint(t, top)
            )
            btn.pack(fill="x", padx=20, pady=3)

    def _buy_hint(self, hint_type: HintType, win: tk.Toplevel):
        success, msg, _ = self.engine.trigger_hint(hint_type)
        win.destroy()
        if success:
            messagebox.showinfo("💡 Hint Used", msg)
            self._update_profile_bar()
            self.lbl_range_bounds.config(text=f"Current Range: [ {self.engine.current_min} ... {self.engine.current_max} ]")
        else:
            messagebox.showerror("Error", msg)

    def _toggle_sound(self):
        self.sound.enabled = not self.sound.enabled
        self.btn_toggle_sound.config(text=f"🔊 Sound: {'ON' if self.sound.enabled else 'OFF'}")

    def _refresh_all_tabs(self):
        # Refresh Stats
        prof = self.storage.get_active_profile()
        summary = StatsAnalyzer.calculate_player_summary(prof)
        history = prof.get("match_history", [])
        guess_counts = [m["guesses"] for m in history if m.get("won")]
        hist = StatsAnalyzer.generate_ascii_histogram(guess_counts)

        stats_txt = f"""
==================================================
           PLAYER STATISTICS & ANALYTICS
==================================================
• Matches Played : {summary['total_played']}
• Matches Won    : {summary['total_won']}
• Win Rate       : {summary['win_rate_pct']}%
• Current Streak : {summary['current_streak']} (Best: {summary['best_streak']})
• Average Guesses: {summary['average_guesses']}
• Fastest Time   : {summary['fastest_time_sec']}s

{hist}
"""
        self.stats_text.delete("1.0", tk.END)
        self.stats_text.insert("1.0", stats_txt)

        # Refresh Achievements
        self.ach_listbox.delete(0, tk.END)
        unlocked = set(prof.get("achievements", []))
        for ach_id, data in ACHIEVEMENT_DEFINITIONS.items():
            status = "✔ UNLOCKED" if ach_id in unlocked else "🔒 LOCKED"
            self.ach_listbox.insert(tk.END, f"{data['icon']} {data['name']} [{status}] - {data['desc']}")

        # Refresh Leaderboard
        self.lead_listbox.delete(0, tk.END)
        board = self.storage.data.get("leaderboard", [])
        for i, row in enumerate(board[:20], 1):
            self.lead_listbox.insert(tk.END, f"#{i:2d} | {row['player']} | Score: {row['score']} | Guesses: {row['guesses']} | Time: {row['time_sec']}s")


def launch_gui():
    """Entry point for launching the Tkinter GUI."""
    root = tk.Tk()
    app = DesktopApp(root)
    root.mainloop()


if __name__ == "__main__":
    launch_gui()
