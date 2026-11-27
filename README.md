# 🔮 S.I.A. (Smart Interactive Algorithm) — Number Oracle (110+ Features)

<!-- portfolio-summary:start -->
## Project overview
**About:** Python number-guessing game suite with interactive web, desktop and terminal modes, multiple game types, hints and statistics.
**Deployment:** Local web mode only. Its prototype stores game and leaderboard state in one shared server process without user authentication.
<!-- portfolio-summary:end -->

A feature-complete, enterprise-grade Python Number Guessing Gaming Suite featuring **110+ advanced features**, 3 unique user interfaces (**Rich Terminal CLI**, **Modern Desktop GUI**, and **Interactive Web App**), AI dueling algorithms, a persistent RPG progression economy, sound effects & voice synthesis, multi-language localization, and comprehensive statistical analytics.

---

## 🚀 Quick Start & Launch Modes

### 1. 🖥️ Interactive Terminal CLI (Default)
```bash
python main.py
# or
python main.py --cli
```

### 2. 🪟 Modern Desktop GUI (Tkinter Dark Mode)
```bash
python main.py --gui
```

### 3. 🌐 Interactive Full-Featured Web App (Browser UI)
```bash
python main.py --web --port 8080
```
Open **`http://localhost:8080`** in any web browser.

### 4. ⚡ Quick Standalone Mode
```bash
python guessing_game.py --quick
```

---

## 🌟 110+ Feature Categorized Matrix

### 🎯 1. Game Modes (15 Features)
1. **Classic Mode**: Standard high/low number guessing with score & attempt tracking.
2. **Time Attack Mode**: Speedrun countdown timer (30s/45s/60s) with speed bonus multipliers.
3. **Survival Hearts Mode**: Finite heart lives (`❤️❤️❤️`). Wrong guesses cost lives.
4. **Reverse Guesser (AI Guesses)**: Player picks a secret number; AI uses binary search & heuristics to deduce it.
5. **AI Battle Duel**: Turn-based duel against AI bots. First to guess the secret number wins!
6. **Pass & Play 2-Player**: Local multiplayer duel taking alternating turns on the same device.
7. **Warm / Cold Proximity Mode**: Real-time thermal feedback (*Boiling Hot*, *Warm*, *Cold*, *Freezing*).
8. **Mystery Math Clues Mode**: Deduces numbers using mathematical riddles (primes, factors, digit sums).
9. **Bulls & Cows (Mastermind)**: 4-digit code deduction (*Bulls* = exact position, *Cows* = misplaced).
10. **Range Squeeze (Shrinking Box)**: Valid bounds visibly clamp and tighten after every single guess.
11. **Blindfolded / Hardcore Mode**: No higher/lower feedback until the final 2 attempts.
12. **Endless Streak Multiplier**: High-streak mode with escalating range and score multipliers.
13. **Daily Seeded Challenge**: Deterministic daily puzzle synchronized with today's calendar date.
14. **Boss Rush Gauntlet**: Battle 5 AI bosses with unique dialogues and puzzle-solving mechanics.
15. **Custom Sandbox Mode**: Freely configure min, max, attempt count, timer, and RNG seeds.

### 💡 2. Advanced Hints & Power-Ups (15 Features)
16. **Even / Odd Parity Clue**: Reveals if the number is even or odd.
17. **Prime / Composite Clue**: Tests and reveals primality status.
18. **Divisibility & Factors**: Reveals small prime factors and total divisor count.
19. **Digit Sum Clue**: Reveals the sum of all digits in the secret number.
20. **50/50 Range Halver**: Eliminates 50% of the remaining search space.
21. **Nearest Multiple**: Reveals nearest multiple of 5 and 10.
22. **Binary / Hex / Roman Code**: Reveals bit length, hex representation, and Roman numerals.
23. **Proximity Radar**: Temperature radar meter with exact distance brackets.
24. **Quantum 3-Choice**: Gives 3 numbers, one of which is guaranteed to be correct.
25. **Coin-Purchasable Hints**: Dynamic in-game store powered by coins earned from victories.
26. **Time Rewind (Undo)**: Restores a lost attempt / heart lifeline.
27. **Chronos Time Freeze**: Adds +15 bonus seconds to the timer in Time Attack.
28. **X-Ray Digit Peek**: Reveals the first or last digit of the secret number.
29. **Guardian Shield**: Grants immunity from losing an attempt on the next wrong guess.
30. **Square / Root Relation**: Reveals if the number is a perfect square.

### ⚙️ 3. Difficulty Presets & Custom Scales (10 Features)
31. **Easy Preset**: Range 1 to 50, 12 attempts, rich hints.
32. **Medium Preset**: Range 1 to 100, 8 attempts, balanced scoring.
33. **Hard Preset**: Range 1 to 500, 7 attempts, tight timer.
34. **Expert Preset**: Range 1 to 1,000, 6 attempts, high precision.
35. **Nightmare Preset**: Range 1 to 10,000, 10 attempts.
36. **Negative Integer Range**: Range -50 to +50 with positive/negative bounds.
37. **Decimal Float Mode**: Precision floating point mode (0.0 to 100.0).
38. **Custom Min/Max Validation**: Any custom range configured by the user.
39. **Adaptive Dynamic Difficulty (DDA)**: Adjusts rewards and challenges based on win streaks.
40. **Seeded Custom Matches**: Shareable RNG seeds to play identical matches with friends.

### 👤 4. Player Profiles & Progression (10 Features)
41. **Multi-User Profile System**: Create, switch, and delete player profiles.
42. **XP & Level Progression**: Experience point gain formula per match performance.
43. **Titles & Ranks**: Level-based titles (*Novice Guesser* ➔ *Oracle of Infinity*).
44. **Virtual Coin Economy**: Earn coins from victories, streaks, and achievements.
45. **Customizable Avatars**: Character avatars and profile icons.
46. **Streak Tracking**: Active win streaks and all-time highest streak records.
47. **Efficiency Ratings**: Information theory scoring compared against $\lceil\log_2(N)\rceil$.
48. **Match History Log**: Stores the last 100 matches per profile.
49. **Quick-Launch Favorites**: Instant match replay and favorite mode presets.
50. **Data Privacy & Reset**: Profile reset and offline storage options.

### 📊 5. Statistics, Analytics & Graphing (10 Features)
51. **Comprehensive Stats Dashboard**: Total played, won, lost, and win rate percentage.
52. **Best Guess Records**: Lowest guess count recorded per mode and difficulty.
53. **Speedrun Millisecond Timer**: High-precision speedrun timer.
54. **ASCII Guess Distribution Histogram**: Bar chart showing historical guess counts.
55. **Entropy & Binary Search Benchmark**: Mathematical efficiency vs $\log_2(N)$.
56. **Hot/Cold Proximity Trends**: Average proximity per guess.
57. **Range Coverage Heatmap**: Visual span of narrowed bounds.
58. **Streak History**: History of winning streaks and recovery records.
59. **XP & Coin Timeline**: Historical progression logs.
60. **Exportable Summary Cards**: Export performance summaries directly to CSV or Markdown.

### 🏆 6. Achievements & Badges (10 Features)
61. **First Blood**: Win your first match.
62. **Bullseye**: Guess the secret number on the very 1st try (1 in 100 luck!).
63. **Binary Master**: Win in $\le \lceil\log_2(N)\rceil$ attempts.
64. **Speed Demon**: Win in under 5.0 seconds.
65. **Clutch King**: Win on your final remaining attempt/second.
66. **Centurion**: Win 100 total matches across all modes.
67. **Big Brain**: Win in Blindfolded / Hardcore mode.
68. **Sherlock**: Win on Hard+ without using hints.
69. **Richie Rich**: Accumulate 1,000 total coins.
70. **Daily Devotee**: Complete a daily challenge.

### 💾 7. Storage, Replays & Exporters (10 Features)
71. **Auto-Save Game State**: Automatically saves progress on exit.
72. **Resume Suspended Sessions**: Seamlessly resume unfinished rounds.
73. **JSON Database**: Lightweight storage in `game_data.json`.
74. **CSV Statistics Export**: One-click export to `export_stats.csv`.
75. **Markdown Match Reports**: Professional markdown reports (`match_report.md`).
76. **Profile Backup & Restore**: Easy JSON profile backup and restore.
77. **Global High Score Leaderboard**: Ranked table sorted by score, attempts, and time.
78. **Step-by-Step Replay Theater**: Step-by-step playback of any previous match.
79. **Shareable Match Codes**: Compact codes to share challenges.
80. **Offline Local Fallback**: 100% functionality without internet connection.

### 🎨 8. Audio, Visuals & Themes (10 Features)
81. **6 Terminal ANSI Color Themes**: Cyberpunk, Matrix, Dracula, Synthwave, Forest, Amber.
82. **ASCII Art Banners & Trophies**: Beautiful ASCII banners, victory trophies, and skulls.
83. **Dynamic Progress Bars**: Terminal and GUI progress bars for attempts and time.
84. **Audio Sound Effects**: Windows `winsound` and cross-platform frequency beeps.
85. **Text-To-Speech (TTS) Option**: Voice announcer synthesis.
86. **Confetti Celebration Engine**: Canvas particle physics celebration.
87. **Animated Countdowns**: Match countdown and timer indicators.
88. **Screen Clear & Auto-Centering**: Clean terminal screen buffering.
89. **Heart Icons Lives Display**: Dynamic hearts (`❤️❤️❤️🖤🖤`).
90. **Interactive Menu System**: Keyboard navigation and instant validation.

### 🖥️ 9. Desktop GUI & Web Interfaces (10 Features)
91. **Tkinter Desktop Application**: Sleek modern dark mode desktop app.
92. **Full-Featured Web Application**: Zero-dependency standard library web server.
93. **Glassmorphism Web UI**: Translucent glass panels with glow effects.
94. **Live Range Visualizer Gauge**: Visual slider track showing narrowing bounds.
95. **Virtual On-Screen Numpad**: 12-key numpad for touchscreen and mouse play.
96. **Audio FX Toggles**: Built-in sound toggles in both GUI and Web.
97. **Leaderboard & Achievements Modals**: Interactive popup modals.
98. **Real-Time Timers**: Live animated clocks and countdowns.
99. **Tabbed Navigation Bar**: Tabbed views for Arena, Modes, Stats, Achievements, Leaderboard.
100. **Live Theme Switcher**: 1-click theme switching across Cyberpunk, Matrix, and Dracula.

### 🌐 10. Accessibility, Localization & Dev Tools (10 Features)
101. **Multi-Language Localization (7 Languages)**:
    - 🇬🇧 English (`en`)
    - 🇪🇸 Spanish (`es`)
    - 🇫🇷 French (`fr`)
    - 🇩🇪 German (`de`)
    - 🇮🇳 Hindi (`hi`)
    - 🇯🇵 Japanese (`ja`)
    - 🇵🇹 Portuguese (`pt`)
102. **Colorblind Friendly Mode**: High-contrast non-color-reliant visual cues.
103. **Screen-Reader Friendly Mode**: Clear textual descriptions without ANSI clutter.
104. **Built-in Cheat Codes & Debug Commands**:
    - `/reveal` or `/cheat`: Reveals secret number
    - `/addlives` or `/heal`: Adds +3 attempts
    - `/godmode`: Unlimited attempts
    - `/addcoins`: Adds +100 virtual coins
105. **Interactive Tutorial**: Step-by-step beginner guide.
106. **Math Strategy Guide**: Binary search ($\log_2 N$) explanation with interactive demo.
107. **Rich CLI Arguments**: `--cli`, `--gui`, `--web`, `--port`, `--mode`, `--difficulty`, `--cheat`.
108. **Unit Test Suite**: 100% automated test coverage in `tests/`.
109. **Configuration Manager**: Persistent settings for audio, language, themes.
110. **Modular Architecture**: Clean separation of Concerns across `engine/`, `cli/`, `gui/`, and `web/`.

---

## 🧪 Running Automated Tests
```bash
python -m unittest discover tests
```

---

## 📁 Project Architecture
```
number-guessing-game-python-main/
├── engine/
│   ├── __init__.py           # Package exports
│   ├── game_engine.py        # Master state machine & scoring
│   ├── modes.py              # 15 Game modes & difficulties
│   ├── hints.py              # 15 Mathematical hint & power-up algorithms
│   ├── ai_guesser.py         # Binary search AI & 5 Boss personalities
│   ├── storage.py            # JSON database, CSV & Markdown exporters
│   ├── stats.py              # Analytics, entropy & ASCII histograms
│   ├── achievements.py       # Trophies & reward triggers
│   ├── localization.py       # 7-Language translation dictionaries
│   ├── audio.py              # Sound effects & voice synthesizer
│   └── themes.py             # ANSI color palettes & ASCII banners
├── cli/
│   ├── __init__.py
│   └── terminal_ui.py        # Rich interactive CLI menus & game loops
├── gui/
│   ├── __init__.py
│   └── desktop_app.py        # Modern Tkinter dark-mode desktop app
├── web/
│   ├── __init__.py
│   ├── server.py             # Zero-dependency Python HTTP REST server
│   └── static/
│       ├── index.html        # Glassmorphic HTML5 UI layout
│       ├── style.css         # Cyberpunk/Neon CSS3 styles & animations
│       └── app.js            # Web Audio synthesis, confetti & client loop
├── tests/
│   ├── __init__.py
│   ├── test_game_engine.py   # Engine lifecycle & rule tests
│   ├── test_ai.py            # AI convergence & boss tests
│   ├── test_hints.py         # Math clue calculations & prime tests
│   └── test_storage.py       # Profile save/load & export tests
├── main.py                   # Universal CLI/GUI/Web launcher
├── guessing_game.py          # Backward-compatible quick play
└── README.md                 # Master documentation
```
