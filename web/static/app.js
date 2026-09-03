/* Ultimate Number Guessing Suite Frontend App */

// Web Audio API Synthesizer
class SoundController {
  constructor() {
    this.enabled = true;
    this.ctx = null;
  }

  init() {
    if (!this.ctx) {
      const AudioCtx = window.AudioContext || window.webkitAudioContext;
      if (AudioCtx) this.ctx = new AudioCtx();
    }
  }

  playTone(freq, duration, type = "sine") {
    if (!this.enabled) return;
    this.init();
    if (!this.ctx) return;

    try {
      const osc = this.ctx.createOscillator();
      const gain = this.ctx.createGain();
      osc.type = type;
      osc.frequency.setValueAtTime(freq, this.ctx.currentTime);
      gain.gain.setValueAtTime(0.15, this.ctx.currentTime);
      gain.gain.exponentialRampToValueAtTime(0.001, this.ctx.currentTime + duration);

      osc.connect(gain);
      gain.connect(this.ctx.destination);
      osc.start();
      osc.stop(this.ctx.currentTime + duration);
    } catch (e) {}
  }

  playCorrect() {
    const notes = [523, 659, 784, 1046];
    notes.forEach((n, i) => {
      setTimeout(() => this.playTone(n, 0.25, "triangle"), i * 100);
    });
  }

  playWrong() {
    this.playTone(300, 0.15, "sawtooth");
    setTimeout(() => this.playTone(220, 0.25, "sawtooth"), 120);
  }

  playPowerup() {
    this.playTone(600, 0.1, "sine");
    setTimeout(() => this.playTone(900, 0.15, "sine"), 80);
  }

  playClick() {
    this.playTone(800, 0.04, "sine");
  }
}

// Confetti Particle Engine
class ConfettiCannon {
  constructor(canvasId) {
    this.canvas = document.getElementById(canvasId);
    this.ctx = this.canvas ? this.canvas.getContext("2d") : null;
    this.particles = [];
    this.active = false;
    this.resize();
    window.addEventListener("resize", () => this.resize());
  }

  resize() {
    if (this.canvas) {
      this.canvas.width = window.innerWidth;
      this.canvas.height = window.innerHeight;
    }
  }

  fire() {
    if (!this.ctx) return;
    this.particles = [];
    const colors = ["#38bdf8", "#ec4899", "#f59e0b", "#10b981", "#a855f7", "#ffffff"];
    for (let i = 0; i < 120; i++) {
      this.particles.push({
        x: window.innerWidth / 2,
        y: window.innerHeight / 2,
        vx: (Math.random() - 0.5) * 16,
        vy: (Math.random() - 0.7) * 18,
        size: Math.random() * 8 + 4,
        color: colors[Math.floor(Math.random() * colors.length)],
        rotation: Math.random() * 360,
        vr: (Math.random() - 0.5) * 10,
        opacity: 1
      });
    }
    this.active = true;
    this.loop();
  }

  loop() {
    if (!this.active || !this.ctx) return;
    this.ctx.clearRect(0, 0, this.canvas.width, this.canvas.height);

    let alive = 0;
    this.particles.forEach(p => {
      p.x += p.vx;
      p.y += p.vy;
      p.vy += 0.4; // gravity
      p.rotation += p.vr;
      p.opacity -= 0.008;

      if (p.opacity > 0 && p.y < this.canvas.height) {
        alive++;
        this.ctx.save();
        this.ctx.translate(p.x, p.y);
        this.ctx.rotate((p.rotation * Math.PI) / 180);
        this.ctx.fillStyle = p.color;
        this.ctx.globalAlpha = Math.max(0, p.opacity);
        this.ctx.fillRect(-p.size / 2, -p.size / 2, p.size, p.size);
        this.ctx.restore();
      }
    });

    if (alive > 0) {
      requestAnimationFrame(() => this.loop());
    } else {
      this.active = false;
      this.ctx.clearRect(0, 0, this.canvas.width, this.canvas.height);
    }
  }
}

// Master App Controller
class App {
  constructor() {
    this.sound = new SoundController();
    this.confetti = new ConfettiCannon("confetti-canvas");
    this.sessionId = "web_session_" + Math.random().toString(36).substring(2, 9);

    this.currentMode = "classic";
    this.currentDifficulty = "medium";
    this.gameState = null;
    this.metadata = null;
    this.timerInterval = null;
    this.timerSeconds = 0;

    this.themes = ["theme-cyberpunk", "theme-matrix", "theme-dracula"];
    this.currentThemeIdx = 0;

    this.init();
  }

  async init() {
    this.bindEvents();
    await this.fetchMetadata();
    await this.refreshProfileStats();
    await this.startNewMatch();
  }

  bindEvents() {
    // Navigation Tabs
    document.querySelectorAll(".tab-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        this.sound.playClick();
        const tabKey = btn.dataset.tab;
        this.switchTab(tabKey);
      });
    });

    // Sound Toggle
    document.getElementById("btn-sound").addEventListener("click", (e) => {
      this.sound.enabled = !this.sound.enabled;
      e.target.textContent = this.sound.enabled ? "🔊" : "🔇";
    });

    // Theme Toggle
    document.getElementById("btn-theme").addEventListener("click", () => {
      this.currentThemeIdx = (this.currentThemeIdx + 1) % this.themes.length;
      document.body.className = this.themes[this.currentThemeIdx];
      this.sound.playClick();
    });

    // Guess Input & Submit
    const input = document.getElementById("guess-input");
    const submitBtn = document.getElementById("btn-submit-guess");
    submitBtn.addEventListener("click", () => this.submitGuess());
    input.addEventListener("keydown", (e) => {
      if (e.key === "Enter") this.submitGuess();
    });

    // Restart Button
    document.getElementById("btn-restart").addEventListener("click", () => {
      this.sound.playClick();
      this.startNewMatch();
    });

    // Hints Modal
    document.getElementById("btn-open-hints").addEventListener("click", () => {
      this.sound.playClick();
      this.openHintsModal();
    });
    document.getElementById("btn-close-hints").addEventListener("click", () => {
      document.getElementById("hints-modal").classList.remove("active");
    });

    // Numpad Keys
    document.querySelectorAll(".num-key").forEach(k => {
      k.addEventListener("click", () => {
        this.sound.playClick();
        const num = k.dataset.num;
        if (num !== undefined) {
          input.value += num;
        } else if (k.id === "num-clear") {
          input.value = "";
        } else if (k.id === "num-back") {
          input.value = input.value.slice(0, -1);
        }
      });
    });
  }

  switchTab(tabKey) {
    document.querySelectorAll(".tab-btn").forEach(b => {
      b.classList.toggle("active", b.dataset.tab === tabKey);
    });
    document.querySelectorAll(".tab-panel").forEach(p => {
      p.classList.toggle("active", p.id === `panel-${tabKey}`);
    });

    if (tabKey === "stats") this.loadStatsTab();
    if (tabKey === "achievements") this.loadAchievementsTab();
    if (tabKey === "leaderboard") this.loadLeaderboardTab();
  }

  async fetchMetadata() {
    try {
      const res = await fetch("/api/metadata");
      this.metadata = await res.json();
      this.renderModesSelection();
    } catch (e) {
      console.error("Metadata load error", e);
    }
  }

  renderModesSelection() {
    if (!this.metadata) return;

    const modesGrid = document.getElementById("modes-grid");
    modesGrid.innerHTML = "";
    this.metadata.modes.forEach(m => {
      const card = document.createElement("div");
      card.className = `mode-card-option ${m.id === this.currentMode ? "active" : ""}`;
      card.innerHTML = `
        <div class="mode-card-title">${m.icon} ${m.name}</div>
        <div class="mode-card-desc">${m.desc}</div>
      `;
      card.onclick = () => {
        this.sound.playClick();
        this.currentMode = m.id;
        this.renderModesSelection();
        this.switchTab("arena");
        this.startNewMatch();
      };
      modesGrid.appendChild(card);
    });

    const diffsGrid = document.getElementById("diffs-grid");
    diffsGrid.innerHTML = "";
    this.metadata.difficulties.forEach(d => {
      const card = document.createElement("div");
      card.className = `mode-card-option ${d.id === this.currentDifficulty ? "active" : ""}`;
      card.innerHTML = `
        <div class="mode-card-title">${d.name} (${d.min} - ${d.max})</div>
        <div class="mode-card-desc">${d.desc}</div>
      `;
      card.onclick = () => {
        this.sound.playClick();
        this.currentDifficulty = d.id;
        this.renderModesSelection();
        this.switchTab("arena");
        this.startNewMatch();
      };
      diffsGrid.appendChild(card);
    });
  }

  async startNewMatch() {
    clearInterval(this.timerInterval);
    const movesList = document.getElementById("moves-log-list");
    movesList.innerHTML = '<div class="empty-state">No guesses made yet this round.</div>';
    document.getElementById("guess-input").value = "";

    try {
      const res = await fetch("/api/start", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          session_id: this.sessionId,
          mode: this.currentMode,
          difficulty: this.currentDifficulty
        })
      });
      const data = await res.json();
      this.gameState = data;

      document.getElementById("lbl-mode-tag").textContent = `🎯 ${data.mode.toUpperCase()}`;
      document.getElementById("lbl-diff-tag").textContent = data.difficulty.toUpperCase();
      document.getElementById("feedback-box").textContent = "🎯 New Match Started! Enter your guess.";
      document.getElementById("feedback-box").style.borderLeftColor = "var(--accent-cyan)";

      this.updateRangeBar(data.min, data.max, data.min, data.max);
      this.updateLives(data.max_attempts, 0);

      // Handle Timer
      const timerBox = document.getElementById("timer-box");
      if (data.time_limit > 0) {
        timerBox.style.display = "block";
        this.timerSeconds = data.time_limit;
        document.getElementById("timer-val").textContent = this.timerSeconds;
        this.timerInterval = setInterval(() => {
          this.timerSeconds--;
          document.getElementById("timer-val").textContent = Math.max(0, this.timerSeconds);
          if (this.timerSeconds <= 0) {
            clearInterval(this.timerInterval);
            this.handleTimeOut();
          }
        }, 1000);
      } else {
        timerBox.style.display = "none";
      }

      await this.refreshProfileStats();
    } catch (e) {
      console.error("Match start error", e);
    }
  }

  updateRangeBar(curMin, curMax, totalMin, totalMax) {
    document.getElementById("range-min-label").textContent = curMin;
    document.getElementById("range-max-label").textContent = curMax;

    const span = totalMax - totalMin || 1;
    const leftPct = ((curMin - totalMin) / span) * 100;
    const widthPct = Math.max(2, ((curMax - curMin) / span) * 100);

    const bar = document.getElementById("range-bar");
    bar.style.left = `${leftPct}%`;
    bar.style.width = `${widthPct}%`;
  }

  updateLives(maxLives, usedLives) {
    const remain = Math.max(0, maxLives - usedLives);
    const hearts = "❤️".repeat(remain) + "🖤".repeat(usedLives);
    document.getElementById("hearts-container").textContent = hearts || "💀";
    document.getElementById("lives-count-text").textContent = `(${remain} remaining)`;
  }

  async submitGuess() {
    const input = document.getElementById("guess-input");
    const val = input.value.trim();
    if (!val) return;
    input.value = "";

    try {
      const res = await fetch("/api/guess", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ session_id: this.sessionId, guess: val })
      });
      const data = await res.json();

      const fb = document.getElementById("feedback-box");
      fb.textContent = data.message;

      if (data.won) {
        this.sound.playCorrect();
        this.confetti.fire();
        fb.style.borderLeftColor = "var(--accent-green)";
        clearInterval(this.timerInterval);
      } else if (data.is_game_over) {
        this.sound.playWrong();
        fb.style.borderLeftColor = "var(--accent-rose)";
        clearInterval(this.timerInterval);
      } else {
        this.sound.playWrong();
        fb.style.borderLeftColor = "var(--accent-cyan)";
      }

      this.updateRangeBar(data.current_min, data.current_max, this.gameState.min, this.gameState.max);
      this.updateLives(this.gameState.max_attempts, data.attempts_used);
      this.renderMoveLog(data.history);
      await this.refreshProfileStats();
    } catch (e) {
      console.error("Submit error", e);
    }
  }

  renderMoveLog(history) {
    const movesList = document.getElementById("moves-log-list");
    if (!history || history.length === 0) return;

    movesList.innerHTML = "";
    history.slice().reverse().forEach(h => {
      const item = document.createElement("div");
      item.className = "move-item";
      item.innerHTML = `
        <span class="move-guess">#${h.turn} • Guess: ${h.guess}</span>
        <span>${h.feedback || (h.result === 'correct' ? '🎉 Correct!' : 'Ended')}</span>
      `;
      movesList.appendChild(item);
    });
  }

  async openHintsModal() {
    const modal = document.getElementById("hints-modal");
    modal.classList.add("active");

    const container = document.getElementById("hints-list");
    container.innerHTML = "";

    if (!this.metadata) return;

    this.metadata.hints.forEach(ht => {
      const item = document.createElement("div");
      item.className = "hint-shop-item";
      item.innerHTML = `
        <div>
          <strong>${ht.name}</strong>
          <div style="font-size:0.8rem;color:var(--text-muted);">${ht.desc}</div>
        </div>
        <button class="hint-buy-btn">🪙 ${ht.cost} Buy</button>
      `;
      item.querySelector("button").onclick = () => this.buyHint(ht.id);
      container.appendChild(item);
    });
  }

  async buyHint(hintTypeId) {
    try {
      const res = await fetch("/api/hint", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ session_id: this.sessionId, hint_type: hintTypeId })
      });
      const data = await res.json();
      document.getElementById("hints-modal").classList.remove("active");

      const fb = document.getElementById("feedback-box");
      fb.textContent = data.message;
      if (data.success) {
        this.sound.playPowerup();
        this.updateRangeBar(data.current_min, data.current_max, this.gameState.min, this.gameState.max);
      }
      await this.refreshProfileStats();
    } catch (e) {
      console.error("Hint error", e);
    }
  }

  async refreshProfileStats() {
    try {
      const res = await fetch("/api/stats");
      const data = await res.json();
      document.getElementById("player-lvl-title").textContent = `Lvl ${data.level} ${data.title}`;
      document.getElementById("player-coins").textContent = data.coins;
      document.getElementById("player-streak").textContent = data.current_streak;
    } catch (e) {}
  }

  async loadStatsTab() {
    try {
      const res = await fetch("/api/stats");
      const d = await res.json();
      document.getElementById("kpi-played").textContent = d.total_played;
      document.getElementById("kpi-won").textContent = d.total_won;
      document.getElementById("kpi-winrate").textContent = `${d.win_rate_pct}%`;
      document.getElementById("kpi-avg-guesses").textContent = d.average_guesses;
      document.getElementById("kpi-fastest").textContent = `${d.fastest_time_sec}s`;
      document.getElementById("kpi-streak").textContent = d.best_streak;
    } catch (e) {}
  }

  async loadAchievementsTab() {
    try {
      const res = await fetch("/api/achievements");
      const data = await res.json();
      const grid = document.getElementById("achievements-grid");
      grid.innerHTML = "";

      data.achievements.forEach(ach => {
        const card = document.createElement("div");
        card.className = `achievement-card ${ach.unlocked ? "unlocked" : ""}`;
        card.innerHTML = `
          <div class="ach-icon">${ach.icon}</div>
          <div>
            <div class="ach-title">${ach.name} ${ach.unlocked ? "✔" : "🔒"}</div>
            <div class="ach-desc">${ach.desc}</div>
            <div class="ach-reward">+${ach.xp_reward} XP | +${ach.coin_reward} Coins</div>
          </div>
        `;
        grid.appendChild(card);
      });
    } catch (e) {}
  }

  async loadLeaderboardTab() {
    try {
      const res = await fetch("/api/leaderboard");
      const data = await res.json();
      const tbody = document.getElementById("leaderboard-tbody");
      tbody.innerHTML = "";

      if (!data.leaderboard || data.leaderboard.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" style="text-align:center;color:var(--text-muted);">No records yet.</td></tr>';
        return;
      }

      data.leaderboard.forEach((row, i) => {
        const tr = document.createElement("tr");
        tr.innerHTML = `
          <td>#${i + 1}</td>
          <td>${row.player}</td>
          <td>${row.mode}</td>
          <td>${row.difficulty}</td>
          <td>${row.guesses}</td>
          <td style="color:var(--accent-yellow);font-weight:700;">${row.score}</td>
          <td>${row.time_sec}s</td>
        `;
        tbody.appendChild(tr);
      });
    } catch (e) {}
  }

  handleTimeOut() {
    this.sound.playWrong();
    const fb = document.getElementById("feedback-box");
    fb.textContent = "⏰ TIME IS UP! You ran out of time.";
    fb.style.borderLeftColor = "var(--accent-rose)";
  }
}

// Start client on DOM load
window.addEventListener("DOMContentLoaded", () => {
  window.app = new App();
});
