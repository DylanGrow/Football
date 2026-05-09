import re

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

# 1. Add Hail Mary Button
hail_mary_html = """
  <div style="display: flex; gap: 10px; margin-bottom: 16px;">
    <button class="submit-btn" id="submit-btn" aria-label="Submit Pick" disabled onclick="submitPick()" style="margin-bottom: 0;">
      🏈 SNAP BALL
    </button>
    <button class="submit-btn" id="hail-mary-btn" aria-label="Hail Mary" onclick="hailMary()" style="margin-bottom: 0; background: linear-gradient(135deg, #cc0000, #ff0000); display: none; padding: 16px 12px; font-size: 18px;">
      🙏 HAIL MARY (2X)
    </button>
  </div>
"""
# Replace old submit button with this flex container
old_submit_btn = """<button class="submit-btn" id="submit-btn" aria-label="Submit Pick" disabled onclick="submitPick()">
    🏈 SNAP BALL
  </button>"""
html = html.replace(old_submit_btn, hail_mary_html)

# 2. Audio & Haptics Functions
audio_js = """
// Audio & Haptics System
const audioCtx = new (window.AudioContext || window.webkitAudioContext)();

function announce(text) {
  if ('speechSynthesis' in window) {
    const msg = new SpeechSynthesisUtterance(text);
    msg.pitch = 0.8;
    msg.rate = 1.2;
    window.speechSynthesis.speak(msg);
  }
}

function playWhistle() {
  try {
    if(audioCtx.state === 'suspended') audioCtx.resume();
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = 'triangle';
    osc.frequency.setValueAtTime(2500, audioCtx.currentTime);
    osc.frequency.exponentialRampToValueAtTime(3000, audioCtx.currentTime + 0.3);
    gain.gain.setValueAtTime(0, audioCtx.currentTime);
    gain.gain.linearRampToValueAtTime(0.5, audioCtx.currentTime + 0.1);
    gain.gain.linearRampToValueAtTime(0, audioCtx.currentTime + 0.5);
    osc.connect(gain);
    gain.connect(audioCtx.destination);
    osc.start();
    osc.stop(audioCtx.currentTime + 0.5);
  } catch(e) {}
}

function playBuzzer() {
  try {
    if(audioCtx.state === 'suspended') audioCtx.resume();
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = 'sawtooth';
    osc.frequency.setValueAtTime(100, audioCtx.currentTime);
    gain.gain.setValueAtTime(0.5, audioCtx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + 1);
    osc.connect(gain);
    gain.connect(audioCtx.destination);
    osc.start();
    osc.stop(audioCtx.currentTime + 1);
    if(navigator.vibrate) navigator.vibrate([100, 50, 100, 50, 100]);
  } catch(e) {}
}

function playThud() {
  try {
    if(audioCtx.state === 'suspended') audioCtx.resume();
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.type = 'sine';
    osc.frequency.setValueAtTime(150, audioCtx.currentTime);
    osc.frequency.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + 0.3);
    gain.gain.setValueAtTime(1, audioCtx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + 0.3);
    osc.connect(gain);
    gain.connect(audioCtx.destination);
    osc.start();
    osc.stop(audioCtx.currentTime + 0.3);
    if(navigator.vibrate) navigator.vibrate(100);
  } catch(e) {}
}

"""
html = html.replace('function setMode(mode) {', audio_js + '\nfunction setMode(mode) {')

# 3. Inject Audio calls into events
html = html.replace("state.par = computePar(state.target, PLAYERS, state.category);", "state.par = computePar(state.target, PLAYERS, state.category);\n  playWhistle();")
html = html.replace("showToast('DELAY OF GAME! -1 timeout', true);", "playBuzzer();\n      showToast('DELAY OF GAME! -1 timeout', true);")
html = html.replace("triggerBust();", "triggerBust();\n  playBuzzer();")

html = html.replace("function showLoss() {", "function showLoss() {\n  announce('Turnover on downs!');")
html = html.replace("function showWin() {", "function showWin() {\n  announce('Touchdown!');")
html = html.replace("state.remaining -= statVal;", "state.remaining -= statVal;\n  playThud();\n  if(state.remaining > 0) announce('First Down');")


# 4. Hail Mary Logic
hail_mary_js = """
function hailMary() {
  if (state.gameOver || state.lives > 1) return;
  // Blind pick a random valid player you haven't used yet who has > 0 in this stat
  const validPlayers = PLAYERS.filter(p => !state.usedIds.has(p.name) && getPlayerStat(p, state.category) > 0);
  if (validPlayers.length === 0) return;
  
  const p = validPlayers[Math.floor(Math.random() * validPlayers.length)];
  const baseStat = getPlayerStat(p, state.category);
  const statVal = baseStat * 2; // 2X Multiplier!
  
  // Create a deep copy to show the modified stat in the UI without permanently changing PLAYERS array
  const pModified = JSON.parse(JSON.stringify(p));
  pModified.name = '🙏 ' + p.name + ' (HAIL MARY)';
  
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
      return;
    }
  }

  if (statVal > state.remaining) {
    loseLife(pModified, statVal);
    return;
  }

  state.usedIds.add(p.name);
  state.picks.push(pModified);
  if (state.picks.length === 1) state.ruleApplied = true;
  state.remaining -= statVal;
  
  // Custom stat tracker for Hail Mary (injects the *2)
  pModified.stats[state.category] = statVal;

  renderPicks();
  updateUI();
  playThud();
  announce('What a catch!');

  if (state.remaining === 0) {
    setTimeout(() => showWin(), 400);
  }
}
"""
html = html.replace('function loseLife(p, val) {', hail_mary_js + '\nfunction loseLife(p, val) {')

# 5. UI Logic for Hail Mary visibility
hail_mary_visibility = """
  if (state.lives === 1 && state.picks.length > 0) {
    document.getElementById('hail-mary-btn').style.display = 'block';
  } else {
    document.getElementById('hail-mary-btn').style.display = 'none';
  }
"""
html = html.replace('function updateUI() {', 'function updateUI() {\n' + hail_mary_visibility)


with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Applied Audio, Haptics, and Hail Mary!")
