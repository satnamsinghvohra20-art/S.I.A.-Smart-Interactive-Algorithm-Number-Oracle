"""
Enhanced Python Number Guessing Game.
Maintains 100% backward compatibility with original command line usage
while unlocking all 110+ features of the Ultimate Number Guessing Suite.
"""

import sys
import os

# Fix console encoding on Windows
try:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

# Include directory in module search path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from engine.game_engine import GameEngine, GameState
from engine.modes import GameMode, Difficulty
from cli.terminal_ui import TerminalUI


def run_quick_classic():
    """Quick standalone classic game matching the original simplicity with enhanced polish."""
    print("\n🎮 Python Number Guessing Game (Enhanced Edition)")
    print("=" * 50)
    print("Select a number between 1 and 100.")
    print("Type 'menu' anytime to access the full 110+ Feature Suite!\n")

    engine = GameEngine(mode=GameMode.CLASSIC, difficulty=Difficulty.MEDIUM)
    engine.start_game()

    while engine.state == GameState.IN_PROGRESS:
        guess_str = input("Enter your guess: ").strip()
        if guess_str.lower() in ("menu", "suite", "full"):
            ui = TerminalUI()
            ui.main_menu()
            return
        if guess_str.lower() == "exit":
            print("Thanks for playing!")
            return

        result = engine.process_guess(guess_str)
        print(result.message)

        if result.is_game_over:
            print(f"Number of guesses: {engine.attempts_used}")
            print(f"Time taken: {engine.elapsed_time} seconds\n")
            again = input("Play again? (y/n): ").strip().lower()
            if again == 'y':
                engine.start_game()
            else:
                print("Thanks for playing! Run 'python main.py' for full GUI, Web, and AI modes!")
                break


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--quick":
        run_quick_classic()
    else:
        # Launch full interactive suite
        ui = TerminalUI()
        ui.main_menu()


if __name__ == "__main__":
    main()
