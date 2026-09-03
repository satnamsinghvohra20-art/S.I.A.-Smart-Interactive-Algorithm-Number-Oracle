"""
Terminal Themes, ANSI Color Palettes & ASCII Art Module.
Supports 6 themes: Cyberpunk, Matrix Neon, Dracula, Retro Synthwave, Forest, Classic Amber.
"""

from typing import Dict, Any


class Colors:
    """Standard ANSI color escapes."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    UNDERLINE = "\033[4m"
    BLINK = "\033[5m"
    REVERSE = "\033[7m"

    # Base Foreground
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    # Bright Foreground
    BRIGHT_BLACK = "\033[90m"
    BRIGHT_RED = "\033[91m"
    BRIGHT_GREEN = "\033[92m"
    BRIGHT_YELLOW = "\033[93m"
    BRIGHT_BLUE = "\033[94m"
    BRIGHT_MAGENTA = "\033[95m"
    BRIGHT_CYAN = "\033[96m"
    BRIGHT_WHITE = "\033[97m"

    # Backgrounds
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"


THEMES: Dict[str, Dict[str, str]] = {
    "cyberpunk": {
        "primary": Colors.BRIGHT_CYAN,
        "secondary": Colors.BRIGHT_MAGENTA,
        "accent": Colors.BRIGHT_YELLOW,
        "success": Colors.BRIGHT_GREEN,
        "warning": Colors.YELLOW,
        "danger": Colors.BRIGHT_RED,
        "info": Colors.CYAN,
        "muted": Colors.BRIGHT_BLACK,
        "highlight": Colors.BOLD + Colors.BRIGHT_CYAN,
    },
    "matrix": {
        "primary": Colors.BRIGHT_GREEN,
        "secondary": Colors.GREEN,
        "accent": Colors.BRIGHT_WHITE,
        "success": Colors.BRIGHT_GREEN,
        "warning": Colors.YELLOW,
        "danger": Colors.BRIGHT_RED,
        "info": Colors.GREEN,
        "muted": Colors.DIM + Colors.GREEN,
        "highlight": Colors.BOLD + Colors.BRIGHT_GREEN,
    },
    "dracula": {
        "primary": Colors.BRIGHT_MAGENTA,
        "secondary": Colors.BRIGHT_BLUE,
        "accent": Colors.BRIGHT_YELLOW,
        "success": Colors.BRIGHT_GREEN,
        "warning": Colors.YELLOW,
        "danger": Colors.BRIGHT_RED,
        "info": Colors.BRIGHT_CYAN,
        "muted": Colors.BRIGHT_BLACK,
        "highlight": Colors.BOLD + Colors.BRIGHT_MAGENTA,
    },
    "synthwave": {
        "primary": Colors.BRIGHT_MAGENTA,
        "secondary": Colors.BRIGHT_CYAN,
        "accent": Colors.BRIGHT_YELLOW,
        "success": Colors.BRIGHT_GREEN,
        "warning": Colors.YELLOW,
        "danger": Colors.BRIGHT_RED,
        "info": Colors.MAGENTA,
        "muted": Colors.BRIGHT_BLACK,
        "highlight": Colors.BOLD + Colors.BRIGHT_YELLOW,
    },
    "forest": {
        "primary": Colors.GREEN,
        "secondary": Colors.BRIGHT_GREEN,
        "accent": Colors.YELLOW,
        "success": Colors.BRIGHT_GREEN,
        "warning": Colors.BRIGHT_YELLOW,
        "danger": Colors.RED,
        "info": Colors.CYAN,
        "muted": Colors.BRIGHT_BLACK,
        "highlight": Colors.BOLD + Colors.BRIGHT_GREEN,
    },
    "amber": {
        "primary": Colors.YELLOW,
        "secondary": Colors.BRIGHT_YELLOW,
        "accent": Colors.BRIGHT_WHITE,
        "success": Colors.BRIGHT_YELLOW,
        "warning": Colors.YELLOW,
        "danger": Colors.RED,
        "info": Colors.YELLOW,
        "muted": Colors.DIM + Colors.YELLOW,
        "highlight": Colors.BOLD + Colors.BRIGHT_YELLOW,
    }
}

ASCII_TITLE = r"""
  ███████╗██╗   ██╗███████╗███████╗███████╗██╗███╗   ██╗ ██████╗ 
  ██╔════╝██║   ██║██╔════╝██╔════╝██╔════╝██║████╗  ██║██╔════╝ 
  ██║     ██║   ██║█████╗  ███████╗███████╗██║██╔██╗ ██║██║  ███╗
  ██║     ██║   ██║██╔══╝  ╚════██║╚════██║██║██║╚██╗██║██║   ██║
  ╚██████╗╚██████╔╝███████╗███████║███████║██║██║ ╚████║╚██████╔╝
   ╚═════╝ ╚═════╝ ╚══════╝╚══════╝╚══════╝╚═╝╚═╝  ╚═══╝ ╚═════╝ 
            🎮 ULTIMATE PYTHON NUMBER GUESSING SUITE 🎮
"""

ASCII_TROPHY = r"""
        ___________
       '._==_==_=_.'
       .-\:      /-.
      | (|:.     |) |
       '-|:.     |-'
         \::.    /
          '::. .'
            ) (
          _.' '._
         `"""""""`
"""

ASCII_SKULL = r"""
       .---.
      /     \
     | () () |
      \  ^  /
       |||||
"""

ASCII_VICTORY = r"""
  __      _______ _____ _______ ____  _______     __
  \ \    / /_   _/ ____|__   __/ __ \|  __ \ \   / /
   \ \  / /  | || |       | | | |  | | |__) \ \_/ / 
    \ \/ /   | || |       | | | |  | |  _  / \   /  
     \  /   _| || |____   | | | |__| | | \ \  | |   
      \/   |_____\_____|  |_|  \____/|_|  \_\ |_|   
"""


class ThemeManager:
    """Manages active color themes and styled terminal strings."""

    def __init__(self, default_theme: str = "cyberpunk", colorblind: bool = False):
        self.theme_name = default_theme if default_theme in THEMES else "cyberpunk"
        self.colorblind = colorblind

    def set_theme(self, theme_name: str) -> bool:
        if theme_name in THEMES:
            self.theme_name = theme_name
            return True
        return False

    def toggle_colorblind(self) -> bool:
        self.colorblind = not self.colorblind
        return self.colorblind

    def get(self, color_key: str) -> str:
        palette = THEMES.get(self.theme_name, THEMES["cyberpunk"])
        if self.colorblind:
            if color_key in ("danger", "warning"):
                return Colors.BRIGHT_MAGENTA
            if color_key == "success":
                return Colors.BRIGHT_CYAN
        return palette.get(color_key, Colors.RESET)

    def style(self, text: str, color_key: str) -> str:
        c = self.get(color_key)
        return f"{c}{text}{Colors.RESET}"

    def header_box(self, title: str, subtitle: str = "") -> str:
        p = self.get("primary")
        s = self.get("secondary")
        r = Colors.RESET
        width = 64
        border = "═" * (width - 2)
        top = f"{p}╔{border}╗{r}"
        bot = f"{p}╚{border}╝{r}"

        title_centered = title.center(width - 4)
        mid1 = f"{p}║ {s}{Colors.BOLD}{title_centered}{r}{p} ║{r}"

        if subtitle:
            sub_centered = subtitle.center(width - 4)
            mid2 = f"{p}║ {self.get('muted')}{sub_centered}{r}{p} ║{r}"
            return f"\n{top}\n{mid1}\n{mid2}\n{bot}\n"
        return f"\n{top}\n{mid1}\n{bot}\n"

    def progress_bar(self, current: int, total: int, length: int = 20, prefix: str = "", suffix: str = "") -> str:
        percent = max(0.0, min(1.0, current / total if total > 0 else 0))
        filled = int(length * percent)
        bar = "█" * filled + "░" * (length - filled)
        color = self.get("success") if percent > 0.5 else (self.get("warning") if percent > 0.25 else self.get("danger"))
        return f"{prefix} [{color}{bar}{Colors.RESET}] {int(percent * 100)}% {suffix}"
