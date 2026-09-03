"""
Lightweight Web Server & REST API.
Serves static files and provides JSON endpoints for the web frontend using standard library http.server.
"""

import http.server
import socketserver
import json
import os
import urllib.parse
from typing import Dict, Any

from engine.game_engine import GameEngine, GameState
from engine.modes import GameMode, Difficulty, MODE_CONFIGS, DIFFICULTY_CONFIGS
from engine.hints import HintType, HINT_METADATA
from engine.storage import StorageManager
from engine.stats import StatsAnalyzer
from engine.achievements import ACHIEVEMENT_DEFINITIONS

STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
storage = StorageManager()
active_engines: Dict[str, GameEngine] = {}


class GameRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Custom HTTP Handler serving both REST API endpoints and static web assets."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=STATIC_DIR, **kwargs)

    def do_GET(self):
        url = urllib.parse.urlparse(self.path)
        if url.path.startswith("/api/"):
            self._handle_api_get(url.path)
        else:
            super().do_GET()

    def do_POST(self):
        url = urllib.parse.urlparse(self.path)
        if url.path.startswith("/api/"):
            content_len = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_len).decode("utf-8") if content_len > 0 else "{}"
            try:
                data = json.loads(body)
            except Exception:
                data = {}
            self._handle_api_post(url.path, data)
        else:
            self.send_error(404, "Endpoint not found")

    def _send_json(self, status: int, payload: Any):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(json.dumps(payload).encode("utf-8"))

    def _handle_api_get(self, path: str):
        if path == "/api/metadata":
            modes = [{"id": m.value, "name": cfg["name"], "icon": cfg["icon"], "desc": cfg["desc"]} for m, cfg in MODE_CONFIGS.items()]
            diffs = [{"id": d.value, "name": cfg["name"], "desc": cfg["desc"], "min": cfg["min"], "max": cfg["max"]} for d, cfg in DIFFICULTY_CONFIGS.items()]
            hints = [{"id": ht.value, "name": meta["name"], "cost": meta["cost"], "desc": meta["desc"]} for ht, meta in HINT_METADATA.items()]
            self._send_json(200, {"modes": modes, "difficulties": diffs, "hints": hints})

        elif path == "/api/stats":
            prof = storage.get_active_profile()
            summary = StatsAnalyzer.calculate_player_summary(prof)
            self._send_json(200, summary)

        elif path == "/api/leaderboard":
            board = storage.data.get("leaderboard", [])
            self._send_json(200, {"leaderboard": board[:50]})

        elif path == "/api/achievements":
            prof = storage.get_active_profile()
            unlocked = set(prof.get("achievements", []))
            ach_list = []
            for k, v in ACHIEVEMENT_DEFINITIONS.items():
                item = v.copy()
                item["unlocked"] = k in unlocked
                ach_list.append(item)
            self._send_json(200, {"achievements": ach_list})

        else:
            self.send_error(404, "Unknown API endpoint")

    def _handle_api_post(self, path: str, data: Dict[str, Any]):
        session_id = data.get("session_id", "default_session")

        if path == "/api/start":
            mode_str = data.get("mode", "classic")
            diff_str = data.get("difficulty", "medium")

            try:
                mode = GameMode(mode_str)
            except Exception:
                mode = GameMode.CLASSIC

            try:
                diff = Difficulty(diff_str)
            except Exception:
                diff = Difficulty.MEDIUM

            eng = GameEngine(mode=mode, difficulty=diff, storage=storage)
            eng.start_game()
            active_engines[session_id] = eng

            prof = storage.get_active_profile()
            self._send_json(200, {
                "status": "started",
                "mode": eng.mode.value,
                "difficulty": eng.difficulty.value,
                "min": eng.current_min,
                "max": eng.current_max,
                "max_attempts": eng.max_attempts,
                "time_limit": eng.time_limit,
                "player_coins": prof.get("coins", 100)
            })

        elif path == "/api/guess":
            if session_id not in active_engines:
                self._send_json(400, {"error": "No active match found. Start a game first."})
                return

            eng = active_engines[session_id]
            guess_val = data.get("guess")
            res = eng.process_guess(guess_val)

            prof = storage.get_active_profile()
            self._send_json(200, {
                "won": res.won,
                "is_game_over": res.is_game_over,
                "message": res.message,
                "attempts_used": eng.attempts_used,
                "attempts_left": max(0, eng.max_attempts - eng.attempts_used),
                "current_min": eng.current_min,
                "current_max": eng.current_max,
                "details": res.details,
                "player_coins": prof.get("coins", 0),
                "history": eng.guess_history
            })

        elif path == "/api/hint":
            if session_id not in active_engines:
                self._send_json(400, {"error": "No active match."})
                return

            eng = active_engines[session_id]
            ht_str = data.get("hint_type", "even_odd")
            try:
                ht = HintType(ht_str)
            except Exception:
                ht = HintType.EVEN_ODD

            success, msg, extra = eng.trigger_hint(ht)
            prof = storage.get_active_profile()
            self._send_json(200, {
                "success": success,
                "message": msg,
                "extra": extra,
                "player_coins": prof.get("coins", 0),
                "current_min": eng.current_min,
                "current_max": eng.current_max
            })

        elif path == "/api/ai_turn":
            if session_id not in active_engines:
                self._send_json(400, {"error": "No active match."})
                return
            eng = active_engines[session_id]
            ai_data = eng.make_ai_turn()
            self._send_json(200, ai_data)

        else:
            self.send_error(404, "Endpoint not found")


def start_web_server(port: int = 8080):
    """Launches local web server."""
    os.makedirs(STATIC_DIR, exist_ok=True)
    with socketserver.TCPServer(("", port), GameRequestHandler) as httpd:
        print(f"🚀 Web Application running at http://localhost:{port}")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down web server...")
