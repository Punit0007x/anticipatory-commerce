# Master 3-Minute Demo Video Script
## AgentX PS1 — Anticipatory Commerce (IIT Bombay Techfest)

- **Target Runtime:** 3:00 (180 seconds)
- **Total Word Count:** 395 words (~132 words/minute)
- **Interface URL:** `http://localhost:8765`
- **Resolution:** 1080p (1920×1080) at 60fps

---

## 🛠️ Pre-Recording Checklist (5 Minutes Setup)

1. **Launch the Demo Server:**
   ```bash
   cd /Users/punit007x/Desktop/Projects/ps1-anticipatory-commerce
   ./run_demo.command
   ```
2. **Setup Browser & Recording Area:**
   - Open **Google Chrome** to `http://localhost:8765`
   - Hard Refresh: `Cmd + Shift + R`
   - Reset Zoom to 100%: `Cmd + 0`
   - Hide Bookmarks: `Cmd + Shift + B`
   - Hide Dock (`Cmd + Option + D`) and turn on **Do Not Disturb** (macOS Control Center).
3. **Audio Pre-Check:**
   - Click **`Voice input (en-IN)`**, say: *"show me maroon kurta max 1500"*. Verify transcript appears.
   - Click **`Plain order`** preset to reset the query box.

---

## 📜 Full Verbatim Teleprompter Script

### [0:00 – 0:25] ACT I: The Hook & Core Dilemma
**Screen:** Browser open on `Live counter` tab. Cursor rests gently near the shopper request box.

> *(Calm, confident, conversational)*
>
> "When people shop online or speak with a voice assistant, they don't talk in dropdown filters.
> 
> They speak in fragments, hesitate, and change their mind halfway through.
> 
> Most e-commerce systems force customers to wait until the end of a sentence before firing expensive queries.
> 
> Anticipatory Commerce is an agent that listens word-by-word, predicts structured intent in real time, and shows the right product before the sentence even ends—without ever committing to the wrong one."

---

### [0:25 – 0:55] ACT II: Mid-Sentence Correction & Linguistic Guard
**Screen Action:**
1. Click the preset chip: **`Changed my mind`** (at 0:26).
   *(This automatically streams: "show me maroon size M, oops, XS Tanaro kurta max 1500 for a wedding")*
2. Hover cursor over the **Token Stream** as words highlight.
3. Point cursor to the **Slot Chips** (`size: M` flipping to `size: XS`).
4. Point cursor to the **Commit Gate** (`WAITING` holding during "oops", then turning green `COMMITTED`).

> *(Engaged, instructional)*
>
> "Here’s the catch: committing early earns speed points, but a single wrong commit costs a heavy negative penalty. Precision is everything.
> 
> Watch this live stream. The shopper asks for maroon, size M... and then suddenly corrects themselves: *'oops, XS'*.
> 
> Notice how our incremental parser instantly overwrites the size slot, while our linguistic state machine catches the word *'oops'* and holds the commit gate.
> 
> It refuses to gamble until the sentence closes and the catalogue narrows down to exactly one matching product."

---

### [0:55 – 1:30] ACT III: Live Indian Voice Interaction
**Screen Action:**
1. Click the button: **`Voice input (en-IN)`** (button turns red/pulsing).
2. Look at screen and speak clearly into your mic:
   👉 **"bhaiya, dikhao Strydo hoodie in navy, nahi, in olive green, size M below 1.5k dikhao na"**
   *(Fallback if offline / no mic: simply click the **`Hinglish`** preset chip).*
3. Watch the live transcript land, slots populate (`category: hoodie`, `brand: Strydo`, `colour: olive green`, `size: M`, `max_price: 1500`), and the product card appear on the shelf.

> *(Spoken live into microphone)*:
> **"bhaiya, dikhao Strydo hoodie in navy, nahi, in olive green, size M below 1.5k dikhao na"**
>
> *(Voiceover continues immediately)*:
> "This is real-world Indian commerce.
> 
> The shopper uses conversational Hinglish—mixing colloquial markers like *'bhaiya'* and *'dikhao na'*, negations like *'nahi'*, and vernacular currency formats like *'1.5k'*.
> 
> Our greedy compound parser decodes bilingual synonyms and currency phrasing in a single pass, isolating the exact olive green Strydo hoodie in milliseconds."

---

### [1:30 – 1:55] ACT IV: Budget Awareness & Zero Wasted Searches
**Screen Action:**
1. Move mouse to the **Search Budget** control pills (`1`, `2`, `4`).
2. Click **`1`**, then click **`4`**.
3. Point to the KPI cards: `Searches used: 1` and `Wasted: 0`.

> *(Authoritative, architectural)*
>
> "Anticipation cannot come at the cost of overwhelming the backend.
> 
> Our agent is strictly budget-aware. It maintains a per-request query cache and executes zero speculative searches.
> 
> Whether budgeted for one search or four, the policy evaluates search entropy before querying.
> 
> It waits for decisive signal rather than noisy prepositions—achieving an exact one search per request average with zero wasted lookups."

---

### [1:55 – 2:30] ACT V: Verifiable Benchmark Scorecard
**Screen Action:**
1. Click the top navigation tab: **`Scorecard`** (at 1:56).
2. Hover cursor over the headline KPI: **SCORE: 43.9** (vs 20.0 Baseline).
3. Scroll down slightly to highlight the 4 tag progress bars:
   - `plain`: **100.0%**
   - `correction`: **100.0%**
   - `late_constraint`: **100.0%**
   - `code_mixed`: **100.0%**
4. Click the **`Dev ledger`** tab (at 2:20) and scroll briefly through the 300 verified request rows.

> *(Proud, data-driven)*
>
> "Let’s look at the verified benchmark across all 300 evaluation requests.
> 
> The baseline agent scores 20.0 with 52.7% accuracy. Our agent achieves a SCORE of 43.9—more than double the baseline—with 100% final accuracy and zero wrong commits.
> 
> It maintains perfect 100% accuracy across every single category: plain requests, self-corrections, late constraints, and code-mixed Hinglish queries."

---

### [2:30 – 3:00] ACT VI: Scalability & Closing
**Screen Action:**
1. Click back to **`Live counter`** tab.
2. Smooth zoom or focus in on the final product card and the clean artisan interface.
3. Hold for 2 seconds on the footer: *"made with paper, ink and a little anticipation · AgentX PS1"*.

> *(Inspiring, concise close)*
>
> "Under the hood, AgentX runs in pure Python standard library with zero external LLM API calls, zero GPU dependencies, and an inference latency of just 0.12 milliseconds per word.
> 
> That allows more than 5,000 requests per second on a single CPU core.
> 
> This is anticipatory commerce: the speed of an instant search, the precision of a database, and the warmth of a shopkeeper who finishes your sentence.
> 
> Thank you."

---

## 🎬 Production & Editing Quick-Guide

1. **Recording Tool:** macOS Screen Recording (`Cmd + Shift + 5` ➔ Record Selected Window) or OBS Studio.
2. **Audio Track:**
   - Keep your voiceover crisp and centered.
   - If using background music, keep it instrumental at **−22 dB** and duck to **−28 dB** when speaking.
3. **Trimming:**
   - Trim the initial 1-second pause before your first word.
   - Total final MP4 duration should land right between **2:55 and 3:00**.
4. **Export Settings:**
   - Format: **MP4 (H.264 / AAC)**
   - Resolution: **1920 × 1080 (1080p)**
   - Frame Rate: **60 fps** (or 30 fps)
