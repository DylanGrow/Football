import os

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Gridiron Challenge</title>
<meta name="description" content="A daily NFL stat countdown puzzle game.">
<meta name="theme-color" content="#1a4c26">
<link rel="manifest" href="manifest.json">
<link rel="apple-touch-icon" href="icon.svg">
<style>
  :root {
    --field-green: #1a4c26;
    --field-light: #235e32;
    --line-white: #f0f0f0;
    --jumbo-bg: #111;
    --jumbo-border: #333;
    --led-orange: #ff6600;
    --led-red: #ff0000;
    --led-dim: #442200;
    --leather: #6b3e1b;
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }

  body {
    background-color: var(--field-green);
    background-image: 
      repeating-linear-gradient(
        0deg,
        transparent,
        transparent 50px,
        rgba(255,255,255,0.05) 50px,
        rgba(255,255,255,0.05) 100px
      );
    color: var(--line-white);
    font-family: Impact, "Arial Black", sans-serif;
    min-height: 100vh;
    overflow-x: hidden;
  }

  /* Yard lines */
  body::before {
    content: '';
    position: fixed;
    top: 0; bottom: 0; left: 10%;
    width: 2px;
    background: repeating-linear-gradient(0deg, var(--line-white), var(--line-white) 10px, transparent 10px, transparent 20px);
    z-index: 0;
    opacity: 0.3;
  }
  body::after {
    content: '';
    position: fixed;
    top: 0; bottom: 0; right: 10%;
    width: 2px;
    background: repeating-linear-gradient(0deg, var(--line-white), var(--line-white) 10px, transparent 10px, transparent 20px);
    z-index: 0;
    opacity: 0.3;
  }

  .container {
    position: relative;
    z-index: 1;
    max-width: 680px;
    margin: 0 auto;
    padding: 20px 16px 60px;
  }

  .header {
    text-align: center;
    padding: 10px 0 20px;
  }

  .header-badge {
    display: inline-block;
    background: var(--leather);
    color: var(--line-white);
    font-family: sans-serif;
    font-weight: bold;
    font-size: 14px;
    letter-spacing: 1px;
    padding: 6px 16px;
    border: 2px solid #4a2810;
    border-radius: 20px;
    margin-bottom: 12px;
    text-transform: uppercase;
  }

  .header h1 {
    font-size: clamp(36px, 10vw, 64px);
    letter-spacing: 2px;
    line-height: 1.1;
    color: var(--line-white);
    text-shadow: 4px 4px 0 #000;
    text-transform: uppercase;
  }

  .header-sub {
    font-family: sans-serif;
    font-weight: bold;
    font-size: 18px;
    color: #ffd700;
    margin-top: 10px;
    text-shadow: 1px 1px 2px #000;
  }

  .mode-tabs {
    display: flex;
    gap: 12px;
    justify-content: center;
    margin-top: 18px;
  }

  .mode-tab {
    padding: 10px 24px;
    font-family: Impact, sans-serif;
    font-size: 18px;
    cursor: pointer;
    border: 3px solid var(--jumbo-border);
    transition: all 0.15s;
    background: var(--jumbo-bg);
    color: #666;
    text-transform: uppercase;
    border-radius: 8px;
  }

  .mode-tab.active {
    background: var(--line-white);
    color: var(--jumbo-bg);
    border-color: var(--line-white);
  }

  .controls {
    display: none;
    background: var(--jumbo-bg);
    border: 4px solid var(--jumbo-border);
    padding: 12px;
    margin: 16px 0;
    border-radius: 8px;
  }
  .controls.visible {
    display: flex;
    flex-direction: column;
    gap: 8px;
  }
  .controls select {
    padding: 10px;
    font-family: sans-serif;
    font-size: 16px;
    font-weight: bold;
    background: #222;
    color: var(--led-orange);
    border: 2px solid #444;
    border-radius: 4px;
  }

  .scoreboard {
    background: var(--jumbo-bg);
    border: 8px solid var(--jumbo-border);
    border-radius: 12px;
    padding: 20px 24px;
    margin: 20px 0 16px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.8);
    position: relative;
  }

  /* Adding a speaker grill effect to the scoreboard sides */
  .scoreboard::before, .scoreboard::after {
    content: '';
    position: absolute;
    top: 20px; bottom: 20px;
    width: 20px;
    background: radial-gradient(#333 30%, transparent 31%);
    background-size: 6px 6px;
  }
  .scoreboard::before { left: -30px; }
  .scoreboard::after { right: -30px; }

  .scoreboard-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
  }

  .score-main {
    text-align: center;
    flex: 1;
  }

  .score-label {
    font-family: sans-serif;
    font-weight: bold;
    letter-spacing: 2px;
    font-size: 12px;
    color: #888;
    margin-bottom: 6px;
    text-transform: uppercase;
  }

  .score-number {
    font-family: monospace;
    font-size: clamp(40px, 12vw, 72px);
    line-height: 1;
    color: var(--led-orange);
    text-shadow: 0 0 10px var(--led-orange), 0 0 20px var(--led-orange);
    transition: all 0.3s;
  }

  .score-number.good { color: var(--led-orange); }
  .score-number.warning { color: #ffff00; text-shadow: 0 0 10px #ffff00; }
  .score-number.danger { color: var(--led-red); text-shadow: 0 0 10px var(--led-red); animation: dangerFlicker 0.5s infinite; }
  .score-number.zero { color: #00ff00; text-shadow: 0 0 15px #00ff00; animation: pulse-win 0.5s ease; }

  @keyframes dangerFlicker {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.5; }
  }

  @keyframes pulse-win {
    0% { transform: scale(1); }
    50% { transform: scale(1.1); }
    100% { transform: scale(1); }
  }

  .score-divider {
    width: 4px;
    height: 60px;
    background: #333;
    border-radius: 2px;
  }

  .score-side {
    text-align: center;
    min-width: 80px;
  }

  .score-side .val {
    font-family: monospace;
    font-size: 28px;
    color: var(--led-orange);
    text-shadow: 0 0 5px var(--led-orange);
  }

  .lives-display {
    display: flex;
    gap: 6px;
    justify-content: center;
    margin-top: 6px;
    font-size: 20px;
  }

  .life-icon {
    filter: drop-shadow(0 0 2px #fff);
    transition: all 0.3s;
  }

  .life-icon.lost {
    opacity: 0.2;
    filter: grayscale(1);
  }

  .rule-card {
    background: #ffdb58; /* Penalty flag yellow */
    border: 4px solid #ccaa00;
    padding: 16px;
    margin-bottom: 16px;
    display: flex;
    align-items: flex-start;
    gap: 12px;
    color: #000;
    border-radius: 8px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.5);
    transform: rotate(-1deg);
  }

  .rule-icon {
    font-size: 24px;
    flex-shrink: 0;
  }

  .rule-text {
    font-family: sans-serif;
    font-weight: bold;
    font-size: 18px;
    line-height: 1.4;
  }

  .search-area {
    position: relative;
    margin-bottom: 14px;
  }

  .search-input {
    width: 100%;
    padding: 16px 20px;
    background: #fff;
    border: 4px solid #333;
    color: #000;
    font-family: sans-serif;
    font-weight: bold;
    font-size: 20px;
    outline: none;
    border-radius: 8px;
    transition: border-color 0.2s;
  }

  .search-input:focus {
    border-color: var(--led-orange);
  }

  .search-input:disabled {
    background: #ccc;
    cursor: not-allowed;
  }

  .autocomplete-list {
    position: absolute;
    top: calc(100% + 4px);
    left: 0; right: 0;
    background: #fff;
    border: 4px solid #333;
    border-radius: 8px;
    overflow: hidden;
    z-index: 100;
    max-height: 280px;
    overflow-y: auto;
    color: #000;
    box-shadow: 0 10px 20px rgba(0,0,0,0.5);
  }

  .autocomplete-item {
    padding: 12px 16px;
    cursor: pointer;
    border-bottom: 1px solid #ddd;
    font-family: sans-serif;
    font-weight: bold;
    font-size: 18px;
  }

  .autocomplete-item:hover, .autocomplete-item.selected {
    background: #f0f0f0;
    color: var(--field-green);
  }

  .autocomplete-item em {
    color: var(--led-orange);
    font-style: normal;
  }

  .submit-btn {
    width: 100%;
    padding: 16px;
    background: var(--leather);
    color: #fff;
    border: 4px solid #4a2810;
    font-family: Impact, sans-serif;
    font-size: 24px;
    letter-spacing: 1px;
    cursor: pointer;
    transition: all 0.15s;
    margin-bottom: 16px;
    text-transform: uppercase;
    border-radius: 8px;
    box-shadow: 0 4px 0 #4a2810;
  }

  .submit-btn:hover:not(:disabled) {
    transform: translateY(2px);
    box-shadow: 0 2px 0 #4a2810;
    background: #8b5a2b;
  }

  .submit-btn:disabled {
    opacity: 0.5;
    cursor: not-allowed;
    transform: none;
    box-shadow: 0 4px 0 #222;
    background: #555;
    border-color: #222;
  }

  .picks-label {
    font-family: sans-serif;
    font-weight: bold;
    font-size: 14px;
    color: #fff;
    margin-bottom: 8px;
    text-transform: uppercase;
    text-shadow: 1px 1px 0 #000;
  }

  .picks-list {
    display: flex;
    flex-direction: column;
    gap: 8px;
  }

  .pick-item {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px 16px;
    background: #fff;
    color: #000;
    border: 3px solid #333;
    border-radius: 8px;
    font-family: sans-serif;
    font-weight: bold;
    animation: slideIn 0.2s ease;
  }

  @keyframes slideIn {
    from { opacity: 0; transform: translateX(-20px); }
    to { opacity: 1; transform: translateX(0); }
  }

  .pick-num {
    font-size: 14px;
    color: #666;
    min-width: 28px;
  }

  .pick-name {
    flex: 1;
    font-size: 18px;
  }

  .pick-stat {
    font-size: 16px;
    color: var(--led-orange);
    background: #111;
    padding: 4px 8px;
    border-radius: 4px;
  }

  .pick-remaining {
    font-size: 18px;
    min-width: 48px;
    text-align: right;
    color: #000;
  }

  .bust-flash {
    position: fixed;
    inset: 0;
    background: rgba(255,0,0,0.5);
    z-index: 200;
    pointer-events: none;
    animation: bustFlash 0.5s ease forwards;
  }

  @keyframes bustFlash {
    0% { opacity: 1; }
    100% { opacity: 0; }
  }

  .end-screen {
    display: none;
    position: fixed;
    inset: 0;
    z-index: 300;
    background: rgba(0,0,0,0.9);
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 24px;
    text-align: center;
  }

  .end-screen.visible { display: flex; }

  .end-emoji {
    font-size: 80px;
    margin-bottom: 16px;
    animation: popIn 0.4s cubic-bezier(0.34,1.56,0.64,1);
  }

  @keyframes popIn {
    from { transform: scale(0.3); opacity: 0; }
    to { transform: scale(1); opacity: 1; }
  }

  .end-title {
    font-family: Impact, sans-serif;
    font-size: clamp(32px, 8vw, 64px);
    color: var(--led-orange);
    line-height: 1.1;
    margin-bottom: 12px;
    text-shadow: 2px 2px 0 #fff;
  }

  .end-subtitle {
    font-family: sans-serif;
    font-weight: bold;
    color: #fff;
    font-size: 24px;
    margin-bottom: 24px;
  }

  .end-stats {
    display: flex;
    gap: 16px;
    justify-content: center;
    margin-bottom: 24px;
    flex-wrap: wrap;
  }

  .end-stat {
    background: #222;
    border: 3px solid #555;
    padding: 16px 24px;
    min-width: 120px;
    border-radius: 8px;
  }

  .end-stat .val {
    font-family: monospace;
    font-size: 32px;
    color: var(--led-orange);
  }

  .end-stat .lbl {
    font-size: 12px;
    color: #aaa;
    font-family: sans-serif;
    font-weight: bold;
    margin-top: 4px;
    text-transform: uppercase;
  }

  .share-box {
    background: #111;
    border: 2px solid #333;
    padding: 16px 20px;
    margin-bottom: 20px;
    font-family: monospace;
    font-size: 16px;
    color: #fff;
    max-width: 380px;
    text-align: left;
    white-space: pre-wrap;
    border-radius: 4px;
  }

  .end-buttons {
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
    justify-content: center;
  }

  .btn {
    padding: 14px 28px;
    font-family: Impact, sans-serif;
    font-size: 20px;
    cursor: pointer;
    border: none;
    border-radius: 8px;
    transition: all 0.2s;
    text-transform: uppercase;
  }

  .btn-primary {
    background: var(--leather);
    color: #fff;
    box-shadow: 0 4px 0 #4a2810;
  }
  .btn-primary:hover {
    transform: translateY(2px);
    box-shadow: 0 2px 0 #4a2810;
  }

  .btn-secondary {
    background: #ddd;
    color: #000;
    box-shadow: 0 4px 0 #999;
  }
  .btn-secondary:hover {
    transform: translateY(2px);
    box-shadow: 0 2px 0 #999;
  }

  .toast {
    position: fixed;
    top: 24px;
    left: 50%;
    transform: translateX(-50%) translateY(-80px);
    background: #111;
    color: #fff;
    padding: 16px 24px;
    border: 4px solid var(--led-orange);
    font-family: sans-serif;
    font-weight: bold;
    font-size: 16px;
    z-index: 500;
    transition: transform 0.3s cubic-bezier(0.34,1.56,0.64,1);
    white-space: nowrap;
    border-radius: 8px;
    box-shadow: 0 5px 15px rgba(0,0,0,0.5);
  }

  .toast.show { transform: translateX(-50%) translateY(0); }
  .toast.error {
    border-color: var(--led-red);
    color: var(--led-red);
  }

  @keyframes shake {
    0%, 100% { transform: translateX(0); }
    20% { transform: translateX(-8px); }
    40% { transform: translateX(8px); }
    60% { transform: translateX(-5px); }
    80% { transform: translateX(5px); }
  }
  .shake { animation: shake 0.4s ease; }

</style>
</head>
<body>

<main class="container">
  <div class="header">
    <div class="header-badge">🏈 Gridiron Challenge</div>
    <h1>GRIDIRON<br>COUNTDOWN</h1>
    <div class="header-sub" id="header-desc">Loading...</div>
    
    <div class="mode-tabs">
      <button aria-label="Daily Mode" class="mode-tab active" onclick="setMode('daily')" id="tab-daily">Daily</button>
      <button aria-label="Free Play Mode" class="mode-tab" onclick="setMode('free')" id="tab-free">Free Play</button>
    </div>

    <div class="controls" id="free-play-controls">
      <select id="stat-selector" onchange="changeStatCategory()">
        <optgroup label="Offense">
          <option value="passing_yards">Passing Yards (Target: 50,000)</option>
          <option value="passing_tds">Passing TDs (Target: 300)</option>
          <option value="rushing_yards">Rushing Yards (Target: 10,000)</option>
          <option value="rushing_tds">Rushing TDs (Target: 100)</option>
          <option value="receptions">Receptions (Target: 1,000)</option>
          <option value="receiving_yards">Receiving Yards (Target: 10,000)</option>
        </optgroup>
        <optgroup label="Defense">
          <option value="tackles">Tackles (Target: 1,000)</option>
          <option value="sacks">Sacks (Target: 100)</option>
          <option value="interceptions">Interceptions (Target: 50)</option>
        </optgroup>
      </select>
    </div>
  </div>

  <div class="scoreboard" id="scoreboard">
    <div class="scoreboard-top">
      <div class="score-side">
        <div class="score-label">PICKS</div>
        <div class="val" id="pick-count">0</div>
        <div class="score-label" style="margin-top:4px">PAR <span id="par-display">—</span></div>
      </div>
      <div class="score-divider"></div>
      <div class="score-main">
        <div class="score-label" id="target-label">REMAINING</div>
        <div class="score-number good" id="remaining">0</div>
      </div>
      <div class="score-divider"></div>
      <div class="score-side">
        <div class="score-label">TIMEOUTS</div>
        <div class="lives-display" id="lives-display">
          <span class="life-icon">🏈</span>
          <span class="life-icon">🏈</span>
          <span class="life-icon">🏈</span>
        </div>
      </div>
    </div>
  </div>

  <div class="rule-card" id="rule-card">
    <div class="rule-icon">🟨</div>
    <div class="rule-text" id="rule-text">Loading today's challenge...</div>
  </div>

  <div class="search-area">
    <input
      type="text"
      class="search-input"
      id="search-input"
      aria-label="Search NFL player"
      placeholder="Search NFL player..."
      autocomplete="off"
      spellcheck="false"
    />
    <div class="autocomplete-list" id="autocomplete-list" style="display:none"></div>
  </div>

  <button class="submit-btn" id="submit-btn" aria-label="Submit Pick" disabled onclick="submitPick()">
    🏈 SNAP BALL
  </button>

  <div class="picks-section">
    <div class="picks-label" id="picks-label" style="display:none">YOUR PICKS</div>
    <div class="picks-list" id="picks-list"></div>
  </div>
</main>

<div class="end-screen" id="end-screen">
  <div class="end-emoji" id="end-emoji">🏆</div>
  <div class="end-title" id="end-title">TOUCHDOWN!</div>
  <div class="end-subtitle" id="end-subtitle">Incredible!</div>
  <div class="end-stats">
    <div class="end-stat">
      <div class="val" id="end-picks">0</div>
      <div class="lbl">PLAYS</div>
    </div>
    <div class="end-stat">
      <div class="val" id="end-par">0</div>
      <div class="lbl">PAR</div>
    </div>
    <div class="end-stat">
      <div class="val" id="end-lives">0</div>
      <div class="lbl">TIMEOUTS LEFT</div>
    </div>
  </div>
  <div class="share-box" id="share-box"></div>
  <div class="end-buttons">
    <button aria-label="Copy Result" class="btn btn-primary" onclick="copyShare()">📋 Copy Result</button>
    <button aria-label="Play Again" class="btn btn-secondary" id="play-again-btn" onclick="startFreePlay()">🔄 Free Play</button>
  </div>
</div>

<div class="toast" id="toast"></div>

<script>
let PLAYERS = [];

const STAT_CONFIG = {
  passing_yards: { label: "Passing Yards", target: 50000, desc: "Count down from 50,000 passing yards" },
  passing_tds: { label: "Passing TDs", target: 300, desc: "Count down from 300 passing touchdowns" },
  rushing_yards: { label: "Rushing Yards", target: 10000, desc: "Count down from 10,000 rushing yards" },
  rushing_tds: { label: "Rushing TDs", target: 100, desc: "Count down from 100 rushing touchdowns" },
  receptions: { label: "Receptions", target: 1000, desc: "Count down from 1,000 receptions" },
  receiving_yards: { label: "Receiving Yards", target: 10000, desc: "Count down from 10,000 receiving yards" },
  tackles: { label: "Tackles", target: 1000, desc: "Count down from 1,000 tackles" },
  sacks: { label: "Sacks", target: 100, desc: "Count down from 100 sacks" },
  interceptions: { label: "Interceptions", target: 50, desc: "Count down from 50 interceptions" }
};

let state = {
  mode: 'daily',
  category: 'passing_yards',
  target: 50000,
  remaining: 50000,
  lives: 3,
  picks: [],
  usedIds: new Set(),
  rule: null,
  ruleApplied: false,
  gameOver: false,
  won: false,
  par: 0,
  seed: 0,
};

let selectedPlayer = null;
let acIndex = -1;

const RULES = [
  { text: 'First player must be a <strong>Quarterback (QB)</strong>', fn: p => p.positions && p.positions.includes('QB') },
  { text: 'First player must be a <strong>Wide Receiver (WR)</strong>', fn: p => p.positions && p.positions.includes('WR') },
  { text: 'First player must be a <strong>Running Back (RB)</strong>', fn: p => p.positions && p.positions.includes('RB') },
  { text: 'First player must be a <strong>Defensive Player</strong> (DE, DT, LB, CB, S)', fn: p => p.positions && p.positions.some(pos => ['DE','DT','LB','CB','S'].includes(pos)) },
  { text: 'First player must have played for the <strong>Dallas Cowboys</strong>', fn: p => p.teams && p.teams.includes('DAL') },
  { text: 'First player must have played for the <strong>Green Bay Packers</strong>', fn: p => p.teams && p.teams.includes('GB') },
  { text: 'First player must have played for the <strong>San Francisco 49ers</strong>', fn: p => p.teams && p.teams.includes('SF') },
  { text: 'First player must be an <strong>Active Player</strong>', fn: p => p.active === true },
  { text: 'First player must be a <strong>Retired Player</strong>', fn: p => p.active === false }
];

function seededRand(seed) {
  let s = seed;
  return function() {
    s = (s * 1664525 + 1013904223) & 0xffffffff;
    return (s >>> 0) / 0xffffffff;
  };
}

function getDailySeed() {
  const d = new Date();
  return d.getFullYear() * 10000 + (d.getMonth() + 1) * 100 + d.getDate();
}

function getPlayerStat(p, category) {
  if (!p.stats || p.stats[category] === undefined) return 0;
  return p.stats[category];
}

function computePar(target, players, category) {
  const sorted = [...players].filter(p => getPlayerStat(p, category) > 0 && getPlayerStat(p, category) <= target)
                             .sort((a, b) => getPlayerStat(b, category) - getPlayerStat(a, category));
  let rem = target;
  let picks = 0;
  const used = new Set();

  while (rem > 0 && picks < 50) {
    const p = sorted.find(x => getPlayerStat(x, category) <= rem && !used.has(x.name));
    if (!p) break;
    used.add(p.name);
    rem -= getPlayerStat(p, category);
    picks++;
  }
  return rem === 0 ? picks : Math.ceil(target / (sorted[0] ? getPlayerStat(sorted[0], category) : target/10));
}

async function loadPlayers() {
  try {
    const res = await fetch('players.json');
    PLAYERS = await res.json();
  } catch(e) {
    PLAYERS = [];
    showToast('Could not load player data', true);
  }
}

async function init() {
  await loadPlayers();
  setMode('daily');
}

function setMode(mode) {
  state.mode = mode;
  document.getElementById('tab-daily').classList.toggle('active', mode === 'daily');
  document.getElementById('tab-free').classList.toggle('active', mode === 'free');
  
  if (mode === 'daily') {
    document.getElementById('free-play-controls').classList.remove('visible');
    
    // Pick daily category
    const dailySeed = getDailySeed();
    const r = seededRand(dailySeed);
    const catKeys = Object.keys(STAT_CONFIG);
    state.category = catKeys[Math.floor(r() * catKeys.length)];
  } else {
    document.getElementById('free-play-controls').classList.add('visible');
    state.category = document.getElementById('stat-selector').value;
  }

  startGame(mode);
}

function changeStatCategory() {
  if (state.mode === 'free') {
    state.category = document.getElementById('stat-selector').value;
    startGame('free');
  }
}

function startGame(mode) {
  let rand;
  if (mode === 'daily') {
    state.seed = getDailySeed();
  } else {
    state.seed = Math.floor(Math.random() * 999999);
  }
  rand = seededRand(state.seed);

  const ruleIdx = Math.floor(rand() * RULES.length);
  state.rule = RULES[ruleIdx];

  const config = STAT_CONFIG[state.category];
  state.target = config.target;
  state.remaining = config.target;
  state.lives = 3;
  state.picks = [];
  state.usedIds = new Set();
  state.ruleApplied = false;
  state.gameOver = false;
  state.won = false;
  state.par = computePar(state.target, PLAYERS, state.category);

  document.getElementById('header-desc').textContent = config.desc;
  document.getElementById('target-label').textContent = config.label.toUpperCase() + " REMAINING";

  updateUI();
  document.getElementById('end-screen').classList.remove('visible');
  document.getElementById('search-input').value = '';
  document.getElementById('search-input').disabled = false;
  document.getElementById('submit-btn').disabled = true;
  document.getElementById('picks-list').innerHTML = '';
  document.getElementById('picks-label').style.display = 'none';
  selectedPlayer = null;
  hideAutocomplete();
  document.getElementById('par-display').textContent = state.par;
}

function startFreePlay() {
  document.getElementById('end-screen').classList.remove('visible');
  setMode('free');
}

function updateUI() {
  const rem = state.remaining;
  const el = document.getElementById('remaining');
  // Format number with commas
  el.textContent = rem.toLocaleString();
  
  const pct = rem / state.target;
  el.className = 'score-number ' + (rem === 0 ? 'zero' : pct > 0.5 ? 'good' : pct > 0.2 ? 'warning' : 'danger');

  document.getElementById('pick-count').textContent = state.picks.length;

  const lifeEls = document.querySelectorAll('.life-icon');
  lifeEls.forEach((el, i) => {
    el.classList.toggle('lost', i >= state.lives);
  });

  const ruleEl = document.getElementById('rule-text');
  if (!state.ruleApplied) {
    ruleEl.innerHTML = 'FLAG ON PLAY: ' + state.rule.text;
    document.getElementById('rule-card').style.opacity = '1';
  } else {
    ruleEl.innerHTML = '✅ <em style="opacity:0.6">Rule satisfied</em>';
    document.getElementById('rule-card').style.opacity = '0.5';
  }
}

function renderPicks() {
  const list = document.getElementById('picks-list');
  list.innerHTML = '';
  document.getElementById('picks-label').style.display = state.picks.length ? 'block' : 'none';

  let running = state.target;
  state.picks.forEach((p, i) => {
    const statVal = getPlayerStat(p, state.category);
    running -= statVal;
    
    // Format stat val
    const formattedStat = Number.isInteger(statVal) ? statVal.toLocaleString() : statVal.toFixed(1);
    const formattedRun = Number.isInteger(running) ? running.toLocaleString() : running.toFixed(1);
    
    const item = document.createElement('div');
    item.className = 'pick-item';
    item.innerHTML = `
      <span class="pick-num">#${i+1}</span>
      <span class="pick-name">${p.name}</span>
      <span class="pick-stat">-${formattedStat}</span>
      <span class="pick-remaining">${formattedRun}</span>
    `;
    list.appendChild(item);
  });
}

function stripAccents(s) {
  return s.normalize('NFD').replace(/[\u0300-\u036f]/g, '');
}

document.getElementById('search-input').addEventListener('input', function() {
  const q = stripAccents(this.value.trim().toLowerCase());
  selectedPlayer = null;
  document.getElementById('submit-btn').disabled = true;

  if (q.length < 2) { hideAutocomplete(); return; }

  const matches = PLAYERS
    .filter(p => {
      if (state.usedIds.has(p.name)) return false;
      const statVal = getPlayerStat(p, state.category);
      if (statVal <= 0) return false; // Must have the stat!
      const norm = stripAccents(p.name.toLowerCase());
      if (!norm.includes(q)) return false;
      if (q.length / p.name.length <= 0.5) return false;
      return true;
    })
    .sort((a, b) => {
      const aNorm = stripAccents(a.name.toLowerCase());
      const bNorm = stripAccents(b.name.toLowerCase());
      const aStart = aNorm.startsWith(q);
      const bStart = bNorm.startsWith(q);
      if (aStart && !bStart) return -1;
      if (!aStart && bStart) return 1;
      return getPlayerStat(b, state.category) - getPlayerStat(a, state.category);
    })
    .slice(0, 10);

  if (!matches.length) { hideAutocomplete(); return; }

  const list = document.getElementById('autocomplete-list');
  list.style.display = 'block';
  list.innerHTML = '';
  acIndex = -1;

  matches.forEach(p => {
    const isFirstPick = state.picks.length === 0 && !state.ruleApplied;
    const violatesRule = isFirstPick && !state.rule.fn(p);
    const statVal = getPlayerStat(p, state.category);
    const tooBig = statVal > state.remaining;

    const item = document.createElement('div');
    item.className = 'autocomplete-item' + (violatesRule ? ' invalid-rule' : '') + (tooBig ? ' too-big-item' : '');

    const norm = stripAccents(p.name);
    const normLower = norm.toLowerCase();
    const idx = normLower.indexOf(q);
    let highlighted = p.name;
    if (idx !== -1) {
      const before = p.name.substring(0, idx);
      const match = p.name.substring(idx, idx + q.length);
      const after = p.name.substring(idx + q.length);
      highlighted = before + '<em>' + match + '</em>' + after;
    }

    item.innerHTML = `<span>${highlighted}</span>`;
    item.addEventListener('click', () => selectPlayer(p));
    
    if (violatesRule) item.title = 'Warning: violates opening rule - costs a timeout!';
    if (tooBig) item.title = 'Warning: stat is too big, you will bust!';

    list.appendChild(item);
  });
});

document.getElementById('search-input').addEventListener('keydown', function(e) {
  const list = document.getElementById('autocomplete-list');
  const items = list.querySelectorAll('.autocomplete-item');
  if (e.key === 'ArrowDown') {
    e.preventDefault();
    acIndex = Math.min(acIndex + 1, items.length - 1);
    items.forEach((it, i) => it.classList.toggle('selected', i === acIndex));
  } else if (e.key === 'ArrowUp') {
    e.preventDefault();
    acIndex = Math.max(acIndex - 1, 0);
    items.forEach((it, i) => it.classList.toggle('selected', i === acIndex));
  } else if (e.key === 'Enter') {
    e.preventDefault();
    if (acIndex >= 0 && items[acIndex]) {
      items[acIndex].click();
    } else if (selectedPlayer) {
      submitPick();
    }
  } else if (e.key === 'Escape') {
    hideAutocomplete();
  }
});

document.addEventListener('click', (e) => {
  if (!e.target.closest('.search-area')) hideAutocomplete();
});

function hideAutocomplete() {
  document.getElementById('autocomplete-list').style.display = 'none';
}

function selectPlayer(p) {
  selectedPlayer = p;
  document.getElementById('search-input').value = p.name;
  document.getElementById('submit-btn').disabled = false;
  hideAutocomplete();
}

function submitPick() {
  if (!selectedPlayer || state.gameOver) return;

  const p = selectedPlayer;
  const statVal = getPlayerStat(p, state.category);

  if (state.usedIds.has(p.name)) {
    showToast('Already drafted ' + p.name + '!', true);
    return;
  }

  if (state.picks.length === 0 && !state.ruleApplied) {
    if (!state.rule.fn(p)) {
      state.lives--;
      triggerBust();
      showToast(`Penalty! ${p.name} violates rule. -1 timeout`, true);

      if (state.lives <= 0) {
        state.gameOver = true;
        setTimeout(() => showLoss(), 600);
      }
      updateUI();
      document.getElementById('search-input').value = '';
      selectedPlayer = null;
      document.getElementById('submit-btn').disabled = true;
      return;
    }
  }

  if (statVal > state.remaining) {
    loseLife(p, statVal);
    return;
  }

  state.usedIds.add(p.name);
  state.picks.push(p);
  if (state.picks.length === 1) state.ruleApplied = true;
  state.remaining -= statVal;

  renderPicks();
  updateUI();

  document.getElementById('search-input').value = '';
  selectedPlayer = null;
  document.getElementById('submit-btn').disabled = true;
  document.getElementById('search-input').focus();

  if (state.remaining === 0) {
    setTimeout(() => showWin(), 400);
  }
}

function loseLife(p, val) {
  state.lives--;
  triggerBust();
  showToast(p ? `${p.name} (${val}) is too much! OVER ON DOWNS. -1 timeout` : 'Turnover! -1 timeout', true);

  if (state.lives <= 0) {
    state.gameOver = true;
    setTimeout(() => showLoss(), 600);
  }

  updateUI();
  document.getElementById('search-input').value = '';
  selectedPlayer = null;
  document.getElementById('submit-btn').disabled = true;
}

function triggerBust() {
  const flash = document.createElement('div');
  flash.className = 'bust-flash';
  document.body.appendChild(flash);
  setTimeout(() => flash.remove(), 500);

  const sb = document.getElementById('scoreboard');
  sb.classList.add('shake');
  setTimeout(() => sb.classList.remove('shake'), 400);
}

function showWin() {
  state.won = true;
  state.gameOver = true;
  const picks = state.picks.length;
  const par = state.par;
  const diff = picks - par;

  let emoji = '🏆';
  let title = 'TOUCHDOWN!';
  let subtitle = '';

  if (diff <= 0) { emoji = '💍'; title = 'SUPER BOWL MVP!'; subtitle = 'Matched or beat par!'; }
  else if (diff <= 2) { emoji = '🎯'; title = 'FIELD GOAL!'; subtitle = 'Just above par. Great drive!'; }
  else { emoji = '🏈'; title = 'FIRST DOWN!'; subtitle = 'You made it. Try to beat par next time.'; }

  showEndScreen(emoji, title, subtitle);
}

function showLoss() {
  const emoji = '❌';
  const title = 'TURNOVER ON DOWNS!';
  const subtitle = `You reached ${state.remaining} left. Out of timeouts!`;
  showEndScreen(emoji, title, subtitle);
}

function showEndScreen(emoji, title, subtitle) {
  document.getElementById('end-emoji').textContent = emoji;
  document.getElementById('end-title').textContent = title;
  document.getElementById('end-subtitle').textContent = subtitle;
  document.getElementById('end-picks').textContent = state.picks.length;
  document.getElementById('end-par').textContent = state.par;
  document.getElementById('end-lives').textContent = state.lives;
  document.getElementById('share-box').textContent = buildShareText();
  document.getElementById('end-screen').classList.add('visible');
}

function buildShareText() {
  const date = new Date().toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
  const mode = state.mode === 'daily' ? `Daily ${date}` : 'Free Play';
  const catLabel = STAT_CONFIG[state.category].label;
  const result = state.won ? `${state.picks.length} plays (par ${state.par})` : `DNF — ${state.remaining} left`;

  const emojiMap = (p, i) => {
    if (!state.won && i >= state.picks.length) return '';
    const pct = getPlayerStat(p, state.category) / state.target;
    if (pct >= 0.5) return '🟩';
    if (pct >= 0.2) return '🟨';
    return '⬜';
  };

  const grid = state.picks.map(emojiMap).join('');

  return `🏈 Gridiron Challenge — ${mode}\nCategory: ${catLabel}\n${result}\n${grid}\nhttps://github.com/`;
}

function copyShare() {
  const text = document.getElementById('share-box').textContent;
  navigator.clipboard.writeText(text).then(() => {
    showToast('Copied to clipboard!');
  });
}

function showToast(msg, isError = false) {
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.className = 'toast' + (isError ? ' error' : '');
  t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 2500);
}

init();
</script>

<script>
  if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
      navigator.serviceWorker.register('./sw.js').then(registration => {
        console.log('SW registered: ', registration);
      }).catch(registrationError => {
        console.log('SW registration failed: ', registrationError);
      });
    });
  }
</script>
</body>
</html>"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)
