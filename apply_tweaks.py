import os
import re

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

# 1. Add CSS for Red Zone and Play Clock
css_injection = """
  body.red-zone {
    background-color: #6a1a1a;
  }
  body.red-zone::before, body.red-zone::after {
    background: repeating-linear-gradient(0deg, #ffaaaa, #ffaaaa 10px, transparent 10px, transparent 20px);
  }
  .red-zone-alert {
    position: absolute;
    top: -15px; left: 50%;
    transform: translateX(-50%);
    background: var(--led-red);
    color: white;
    padding: 2px 10px;
    font-size: 12px;
    font-family: sans-serif;
    font-weight: bold;
    border-radius: 10px;
    animation: dangerFlicker 0.5s infinite;
    display: none;
  }
  body.red-zone .red-zone-alert { display: block; }
"""
html = html.replace("</style>", css_injection + "\n</style>")

# 2. Add Play Clock HTML
play_clock_html = """
      <div class="score-side" id="play-clock-container" style="display:none;">
        <div class="score-label">PLAY CLOCK</div>
        <div class="val" id="play-clock" style="color: #ffff00; font-size: 36px; text-shadow: 0 0 10px #ffff00;">40</div>
      </div>
"""
html = html.replace('<div class="score-main">', play_clock_html + '\n      <div class="score-main">')
html = html.replace('<div class="score-label" id="target-label">REMAINING</div>', '<div class="red-zone-alert">RED ZONE</div>\n        <div class="score-label" id="target-label">REMAINING</div>')

# 3. Add JS Team Colors & Play Clock Variables
js_globals = """
const TEAM_COLORS = {
  'NE': '#002244', 'TB': '#d50a0a', 'SD': '#0080C6', 'NO': '#d3bc8d', 'IND': '#002C5F', 'DEN': '#FB4F14',
  'ATL': '#a71930', 'GB': '#203731', 'NYJ': '#125740', 'MIN': '#4F2683', 'LAC': '#0080C6', 'MIA': '#008E97',
  'PIT': '#FFB612', 'NYG': '#0B2265', 'DET': '#0076b6', 'LAR': '#003594', 'SEA': '#002244', 'KC': '#E31837',
  'SF': '#AA0000', 'OAK': '#000000', 'TEN': '#4B92DB', 'PHI': '#004C54', 'DAL': '#003594', 'BUF': '#00338D',
  'CIN': '#FB4F14', 'ARI': '#97233F', 'CHI': '#0B162A', 'CAR': '#0085CA', 'WAS': '#5A1414', 'BAL': '#241773',
  'LV': '#000000', 'HOU': '#03202f', 'JAX': '#006778', 'CLE': '#311D00'
};

let playClockInterval = null;
let playClockTime = 40;

function resetPlayClock() {
  clearInterval(playClockInterval);
  if (state.gameOver || state.mode === 'free') {
    document.getElementById('play-clock-container').style.display = 'none';
    return;
  }
  document.getElementById('play-clock-container').style.display = 'block';
  playClockTime = 40;
  document.getElementById('play-clock').textContent = playClockTime;
  document.getElementById('play-clock').style.color = '#ffff00';
  document.getElementById('play-clock').style.textShadow = '0 0 10px #ffff00';
  
  playClockInterval = setInterval(() => {
    playClockTime--;
    document.getElementById('play-clock').textContent = playClockTime;
    if (playClockTime <= 10) {
      document.getElementById('play-clock').style.color = '#ff0000';
      document.getElementById('play-clock').style.textShadow = '0 0 10px #ff0000';
    }
    
    if (playClockTime <= 0) {
      clearInterval(playClockInterval);
      state.lives--;
      triggerBust();
      showToast('DELAY OF GAME! -1 timeout', true);
      if (state.lives <= 0) {
        state.gameOver = true;
        setTimeout(() => showLoss(), 600);
      }
      updateUI();
      if (!state.gameOver) resetPlayClock();
    }
  }, 1000);
}
"""
html = html.replace('let selectedPlayer = null;', js_globals + '\nlet selectedPlayer = null;')

# 4. Integrate Play Clock into startGame, submitPick, etc.
html = html.replace('hideAutocomplete();', 'hideAutocomplete();\n  resetPlayClock();')

# Stop clock on win/loss
html = html.replace('state.won = true;', 'state.won = true;\n  clearInterval(playClockInterval);')
html = html.replace("const title = 'TURNOVER ON DOWNS!';", "const title = 'TURNOVER ON DOWNS!';\n  clearInterval(playClockInterval);")

# Reset clock on loseLife
html = html.replace('document.getElementById(\'submit-btn\').disabled = true;\n}', 'document.getElementById(\'submit-btn\').disabled = true;\n  if (!state.gameOver) resetPlayClock();\n}')

# 5. Red Zone logic
red_zone_logic = """
  if (state.target > 0 && rem > 0 && rem <= state.target * 0.2) {
    document.body.classList.add('red-zone');
  } else {
    document.body.classList.remove('red-zone');
  }
"""
html = html.replace('document.getElementById(\'pick-count\').textContent = state.picks.length;', 'document.getElementById(\'pick-count\').textContent = state.picks.length;\n' + red_zone_logic)

# 6. Team Colors in renderPicks
render_picks_injection = """
    const team = p.teams && p.teams[0] ? p.teams[0] : '';
    const color = TEAM_COLORS[team] || '#333';
    item.style.borderLeftColor = color;
    item.style.borderLeftWidth = '8px';
"""
html = html.replace("item.className = 'pick-item';", "item.className = 'pick-item';\n" + render_picks_injection)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Applied: Play Clock, Red Zone, and Team Colors!")
