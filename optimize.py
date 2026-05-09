import re

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

# 1. PWA and SEO tags
head_replacement = """<title>The 1000 Club 🏈</title>
<meta name="description" content="A daily NFL touchdown countdown puzzle game.">
<meta name="theme-color" content="#0a0a12">
<link rel="manifest" href="manifest.json">
<link rel="apple-touch-icon" href="icon.svg">"""
html = html.replace('<title>The 1000 Club 🏈</title>\n<link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap" rel="stylesheet">', head_replacement)

# 2. Font removals
html = re.sub(r"font-family:\s*'VT323',\s*monospace;", "font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-weight: 500;", html)
html = re.sub(r"font-family:\s*'Press Start 2P',\s*monospace;", "font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-weight: 800; letter-spacing: -0.5px;", html)

# 3. Glassmorphism CSS tweaks
glass_css = "backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); background: rgba(255, 255, 255, 0.05); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 16px; box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);"
glass_css_heavy = "backdrop-filter: blur(20px); -webkit-backdrop-filter: blur(20px); background: rgba(10, 10, 18, 0.7); border: 1px solid rgba(255, 255, 255, 0.15); border-radius: 24px; box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);"

# Scoreboard
html = html.replace("background: rgba(18,8,42,0.9);\n    border: 2px solid var(--gold);\n    padding: 20px 24px;\n    margin: 20px 0 16px;\n    box-shadow: var(--shadow), inset 0 0 30px rgba(255,0,255,0.05);", 
                    f"padding: 24px; margin: 20px 0 16px; {glass_css_heavy}")

# Rule card
html = html.replace("background: rgba(0,204,65,0.08);\n    border: 2px solid var(--grass);\n    padding: 12px 16px;\n    margin-bottom: 16px;\n    display: flex;\n    align-items: flex-start;\n    gap: 10px;\n    box-shadow: 0 0 10px rgba(0,204,65,0.2);",
                    f"padding: 16px; margin-bottom: 16px; display: flex; align-items: flex-start; gap: 12px; {glass_css} border-color: rgba(0,204,65,0.3);")

# Search Input
html = html.replace("padding: 12px 16px;\n    background: rgba(255,0,255,0.05);\n    border: 2px solid var(--gold);",
                    f"padding: 16px 20px; {glass_css} border: 1px solid rgba(255,0,255,0.3); border-radius: 12px;")

# Autocomplete list
html = html.replace("background: var(--navy-mid);\n    border: 2px solid var(--gold);\n    overflow: hidden;\n    z-index: 100;\n    box-shadow: var(--shadow-lg);\n    max-height: 280px;",
                    f"{glass_css_heavy} z-index: 100; max-height: 280px; overflow: hidden; border-radius: 12px; margin-top: 8px;")

# Submit Btn
html = html.replace("background: var(--gold);\n    color: var(--navy);\n    border: 2px solid var(--dirt);",
                    f"background: linear-gradient(135deg, var(--gold), #ff0088); color: white; border: none; border-radius: 12px; font-weight: bold;")

# Pick Item
html = html.replace("background: rgba(255,0,255,0.04);\n    border-left: 3px solid var(--grass-light);\n    border-bottom: 1px solid rgba(255,0,255,0.1);",
                    f"{glass_css} border-left: 4px solid var(--grass-light); border-radius: 8px; margin-bottom: 8px; border-bottom: 1px solid rgba(255,255,255,0.05);")

# End Screen
html = html.replace("background: rgba(10,10,18,0.95);", f"{glass_css_heavy}")
html = html.replace("background: rgba(255,0,255,0.06);\n    border: 2px solid var(--gold);", f"{glass_css} border: 1px solid rgba(255,0,255,0.3);")
html = html.replace("background: rgba(10,10,18,0.9);\n    border: 2px solid var(--grass);", f"{glass_css} border: 1px solid rgba(0,204,65,0.3);")

# Buttons in End Screen
html = html.replace("border: 2px solid;\n    transition: all 0.15s;\n    text-transform: uppercase;", "border: none; border-radius: 12px; transition: all 0.2s; text-transform: uppercase; font-weight: bold;")
html = html.replace("background: var(--gold);\n    color: var(--navy);\n    border-color: var(--dirt);", "background: linear-gradient(135deg, var(--gold), #ff0088); color: white;")
html = html.replace("background: transparent;\n    color: var(--chalk);\n    border-color: var(--chalk);", f"{glass_css} color: var(--chalk);")

# Toast
html = html.replace("background: var(--grass);\n    color: var(--navy);\n    padding: 10px 20px;\n    border: 2px solid var(--grass-light);", f"{glass_css_heavy} padding: 12px 24px; color: var(--grass-light); border-color: var(--grass);")

# 4. Accessibility and Semantic HTML
html = html.replace('<div class="container">', '<main class="container">')
html = html.replace('</div>\n\n<!-- End screen -->', '</main>\n\n<!-- End screen -->')
html = html.replace('<button class="mode-tab active"', '<button aria-label="Daily Mode" class="mode-tab active"')
html = html.replace('<button class="mode-tab" onclick="setMode(\'free\')"', '<button aria-label="Free Play Mode" class="mode-tab" onclick="setMode(\'free\')"')
html = html.replace('id="submit-btn" disabled', 'id="submit-btn" aria-label="Submit Pick" disabled')
html = html.replace('id="search-input"\n      placeholder="Search NFL player..."', 'id="search-input"\n      aria-label="Search NFL player"\n      placeholder="Search NFL player..."')
html = html.replace('<button class="btn btn-primary" onclick="copyShare()">', '<button aria-label="Copy Result" class="btn btn-primary" onclick="copyShare()">')
html = html.replace('<button class="btn btn-secondary" id="play-again-btn"', '<button aria-label="Play Again" class="btn btn-secondary" id="play-again-btn"')

# 5. Add Service Worker logic
sw_logic = """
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
</body>"""
html = html.replace("</body>", sw_logic)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Aesthetics and PWA optimization completed.")
