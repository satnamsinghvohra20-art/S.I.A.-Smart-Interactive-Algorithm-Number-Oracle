"""
Audio & Sound Effects Module.
Provides cross-platform audio feedback (Windows winsound / terminal bells / pyttsx3 voice synthesis).
"""

import sys
import threading
import time

try:
    import winsound
    HAS_WINSOUND = True
except ImportError:
    HAS_WINSOUND = False


class SoundEngine:
    """Handles sound effects and voice announcements."""

    def __init__(self, enabled: bool = True, tts_enabled: bool = False):
        self.enabled = enabled
        self.tts_enabled = tts_enabled

    def _play_async(self, func, *args):
        if not self.enabled:
            return
        t = threading.Thread(target=func, args=args, daemon=True)
        t.start()

    def play_beep(self, freq: int = 800, duration_ms: int = 150):
        """Plays a frequency tone."""
        if not self.enabled:
            return

        def _run():
            if HAS_WINSOUND:
                try:
                    winsound.Beep(freq, duration_ms)
                except Exception:
                    pass
            else:
                sys.stdout.write('\a')
                sys.stdout.flush()

        self._play_async(_run)

    def play_correct(self):
        """Fanfare sound for winning/correct guess."""
        def _run():
            if HAS_WINSOUND:
                tones = [(523, 100), (659, 100), (784, 120), (1046, 300)]
                for freq, dur in tones:
                    winsound.Beep(freq, dur)
                    time.sleep(0.02)
            else:
                sys.stdout.write('\a\a')
                sys.stdout.flush()

        self._play_async(_run)

    def play_wrong(self):
        """Low buzzer sound for wrong guess."""
        def _run():
            if HAS_WINSOUND:
                tones = [(300, 150), (220, 250)]
                for freq, dur in tones:
                    winsound.Beep(freq, dur)
                    time.sleep(0.02)
            else:
                sys.stdout.write('\a')
                sys.stdout.flush()

        self._play_async(_run)

    def play_game_over(self):
        """Sad sound for game over."""
        def _run():
            if HAS_WINSOUND:
                tones = [(400, 200), (350, 200), (300, 200), (200, 400)]
                for freq, dur in tones:
                    winsound.Beep(freq, dur)
                    time.sleep(0.03)
            else:
                sys.stdout.write('\a')
                sys.stdout.flush()

        self._play_async(_run)

    def play_powerup(self):
        """Chime for using a hint/powerup."""
        def _run():
            if HAS_WINSOUND:
                tones = [(600, 80), (800, 80), (1200, 160)]
                for freq, dur in tones:
                    winsound.Beep(freq, dur)
            else:
                sys.stdout.write('\a')
                sys.stdout.flush()

        self._play_async(_run)

    def play_level_up(self):
        """Majestic jingle for level up."""
        def _run():
            if HAS_WINSOUND:
                tones = [(440, 100), (554, 100), (659, 100), (880, 350)]
                for freq, dur in tones:
                    winsound.Beep(freq, dur)
                    time.sleep(0.02)
            else:
                sys.stdout.write('\a\a')
                sys.stdout.flush()

        self._play_async(_run)

    def play_tick(self):
        """Clock tick for timer."""
        self.play_beep(1200, 40)

    def speak(self, text: str):
        """Voice announcement if TTS is enabled."""
        if not self.tts_enabled:
            return

        def _run():
            try:
                import pyttsx3
                engine = pyttsx3.init()
                engine.say(text)
                engine.runAndWait()
            except Exception:
                pass

        self._play_async(_run)
