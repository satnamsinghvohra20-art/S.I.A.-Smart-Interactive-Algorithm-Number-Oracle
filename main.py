"""
Master Entry Point for the Ultimate Python Number Guessing Suite.
Usage:
  python main.py                # Launches Interactive Terminal CLI
  python main.py --gui          # Launches Modern Desktop GUI (Tkinter)
  python main.py --web          # Launches Web Application Server (http://localhost:8080)
  python main.py --mode classic --difficulty hard
"""

import sys
import argparse
import os

# Fix Windows console UTF-8 output encoding for emojis and non-ascii characters
try:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

# Ensure package path is accessible
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from engine.modes import GameMode, Difficulty
from cli.terminal_ui import TerminalUI


def main():
    parser = argparse.ArgumentParser(
        description="🎮 Ultimate Python Number Guessing Suite (110+ Advanced Features)"
    )
    parser.add_argument("--cli", action="store_true", help="Launch Rich Terminal CLI (default)")
    parser.add_argument("--gui", action="store_true", help="Launch Modern Desktop GUI (Tkinter)")
    parser.add_argument("--web", action="store_true", help="Launch Interactive Web App Server")
    parser.add_argument("--port", type=int, default=8080, help="Web server port (default: 8080)")
    parser.add_argument("--mode", type=str, default=None, help="Direct mode (classic, time_attack, survival, ai_battle, etc.)")
    parser.add_argument("--difficulty", type=str, default=None, help="Difficulty (easy, medium, hard, expert, nightmare)")
    parser.add_argument("--cheat", action="store_true", help="Enable debug/cheat info")

    args = parser.parse_args()

    if args.gui:
        try:
            from gui.desktop_app import launch_gui
            launch_gui()
        except Exception as e:
            print(f"Error launching Desktop GUI: {e}")
            print("Falling back to CLI mode...")
            ui = TerminalUI()
            ui.main_menu()

    elif args.web:
        try:
            from web.server import start_web_server
            start_web_server(port=args.port)
        except Exception as e:
            print(f"Error starting Web Server: {e}")

    else:
        ui = TerminalUI()
        if args.mode:
            try:
                ui.selected_mode = GameMode(args.mode.lower())
            except Exception:
                pass
        if args.difficulty:
            try:
                ui.selected_difficulty = Difficulty(args.difficulty.lower())
            except Exception:
                pass

        ui.main_menu()


if __name__ == "__main__":
    main()
