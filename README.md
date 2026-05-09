# 🏈 Gridiron Countdown

> The ultimate NFL stat-counting daily puzzle game.

**Gridiron Countdown** is a daily football puzzle game where you count down from massive statistical targets (Passing Yards, Sacks, Interceptions, etc.) to exactly **0** using legendary NFL players.

**[▶ Play the Live Game](https://yourusername.github.io/Gridiron-Countdown/)**

---

## 🎮 How to Play

1.  **Select a Goal:** Every day, a new statistical category is chosen (e.g., "Count down 50,000 Passing Yards").
2.  **The Penalty Flag:** Your first player must satisfy the daily opening rule (e.g., "Must be a Wide Receiver" or "Must have played for the Cowboys").
3.  **Draft Your Roster:** Search for any NFL player. Their career stats in the current category will be subtracted from the total.
4.  **Manage Your Timeouts:** You get **3 Timeouts**. If a player's stats take you over the remaining total, or if you violate the opening rule, you lose a Timeout.
5.  **The Hail Mary:** Down to your last Timeout? Use the **Hail Mary** button for a 2x stat multiplier—but if you bust, it's game over!
6.  **The Two-Minute Warning:** Within 20% of the goal, you enter the **Red Zone**. The field turns red, and the pressure is on!

---

## 🚀 Features

-   ✅ **PWA Ready:** Install it on your phone or desktop for offline play.
-   🎨 **Stadium Aesthetic:** Jumbotron-style scoreboard and realistic turf field.
-   🔊 **Immersive Audio:** Referee whistles, stadium buzzers, and a stadium announcer voice-over.
-   📈 **Multi-Stat Categories:** Passing, Rushing, Receiving, and Defensive stats (Tackles, Sacks, Interceptions).
-   ⚡ **Lightweight:** Zero dependencies, zero remote fonts, adblock friendly, and 100+ Lighthouse score potential.

---

## 🛠️ Deploy to GitHub Pages

1.  Fork or clone this repository.
2.  Ensure your GitHub settings are set to deploy from the `/ (root)` of the `main` branch.
3.  Add the `.nojekyll` file (included) to ensure PWA files are served correctly.

---

## 📂 Project Structure

-   `index.html` — The main game interface.
-   `style.css` — Stadium-themed Gridiron styling.
-   `app.js` — Game engine, audio synthesis, and PWA logic.
-   `players.json` — Comprehensive database of NFL stars and their stats.
-   `sw.js` — Service worker for offline support.

---

*Built for football fans who know their stats. No frameworks. Just the Gridiron.*
