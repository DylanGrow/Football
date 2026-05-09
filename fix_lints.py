import re

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

# 1. CSS to add
new_css = """
  /* Utility and Component Classes for previously inline styles */
  .mt-4 { margin-top: 4px; }
  .hidden { display: none; }
  .action-row { display: flex; gap: 10px; margin-bottom: 16px; }
  .action-row .submit-btn { margin-bottom: 0; }
  .hail-mary-btn { background: linear-gradient(135deg, #cc0000, #ff0000); padding: 16px 12px; font-size: 18px; }
  .play-clock-val { color: #ffff00; font-size: 36px; text-shadow: 0 0 10px #ffff00; }
  .play-clock-val.danger { color: #ff0000; text-shadow: 0 0 10px #ff0000; }
"""
html = html.replace("</style>", new_css + "\n</style>")

# 2. HTML replacements
html = html.replace('class="score-label" style="margin-top:4px"', 'class="score-label mt-4"')
html = html.replace('id="play-clock-container" style="display:none;"', 'id="play-clock-container" class="hidden"')
html = html.replace('class="val" id="play-clock" style="color: #ffff00; font-size: 36px; text-shadow: 0 0 10px #ffff00;"', 'class="val play-clock-val" id="play-clock"')
html = html.replace('id="autocomplete-list" style="display:none"', 'id="autocomplete-list" class="hidden"')

html = html.replace('<div style="display: flex; gap: 10px; margin-bottom: 16px;">', '<div class="action-row">')
html = html.replace('id="submit-btn" aria-label="Submit Pick" disabled onclick="submitPick()" style="margin-bottom: 0;"', 'id="submit-btn" aria-label="Submit Pick" disabled onclick="submitPick()"')
html = html.replace('onclick="hailMary()" style="margin-bottom: 0; background: linear-gradient(135deg, #cc0000, #ff0000); display: none; padding: 16px 12px; font-size: 18px;"', 'onclick="hailMary()" class="submit-btn hail-mary-btn hidden"')

html = html.replace('id="picks-label" style="display:none"', 'id="picks-label" class="hidden"')

# 3. JS Replacements for styles
# The JS manipulates style.display = 'none' / 'block' and style.color. We can change JS to use classList if we want, but inline styles from JS are generally NOT flagged by HTML linters. However, the IDE might be flagging them if the user looks at the DOM. Wait, the IDE flagged lines 721, 728, 757, 765 BEFORE my previous edits. So it's definitely the static HTML attributes.
# But it's good practice to use classList anyway.

html = html.replace("document.getElementById('play-clock-container').style.display = 'none';", "document.getElementById('play-clock-container').classList.add('hidden');")
html = html.replace("document.getElementById('play-clock-container').style.display = 'block';", "document.getElementById('play-clock-container').classList.remove('hidden');")

html = html.replace("document.getElementById('autocomplete-list').style.display = 'block';", "document.getElementById('autocomplete-list').classList.remove('hidden');")
html = html.replace("document.getElementById('autocomplete-list').style.display = 'none';", "document.getElementById('autocomplete-list').classList.add('hidden');")

html = html.replace("document.getElementById('picks-label').style.display = state.picks.length ? 'block' : 'none';", "document.getElementById('picks-label').classList.toggle('hidden', state.picks.length === 0);")

html = html.replace("document.getElementById('hail-mary-btn').style.display = 'block';", "document.getElementById('hail-mary-btn').classList.remove('hidden');")
html = html.replace("document.getElementById('hail-mary-btn').style.display = 'none';", "document.getElementById('hail-mary-btn').classList.add('hidden');")

# Also fix the play clock color logic
html = html.replace("document.getElementById('play-clock').style.color = '#ffff00';\n  document.getElementById('play-clock').style.textShadow = '0 0 10px #ffff00';", "document.getElementById('play-clock').classList.remove('danger');")
html = html.replace("document.getElementById('play-clock').style.color = '#ff0000';\n      document.getElementById('play-clock').style.textShadow = '0 0 10px #ff0000';", "document.getElementById('play-clock').classList.add('danger');")


with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)
