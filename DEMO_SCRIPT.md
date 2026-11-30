# Demo Video Script — AgentX PS1 (3 minutes)

Target length: **2:50–3:00**. Record in 1080p. Narrate live over the screen.

---

## Before you hit record (5 minutes)

1. Run the demo:
   ```bash
   /Users/punit007x/Desktop/Projects/ps1-anticipatory-commerce/run_demo.command
   ```
2. Open **http://localhost:8765** in Chrome. Hard refresh (`Cmd + Shift + R`).
3. Close every other tab, bookmark bar (`Cmd + Shift + B`), and app. Hide the Dock.
4. Set Chrome zoom to **100%** (`Cmd + 0`).
5. Turn on **Do Not Disturb** (Control Center).
6. Test the mic once: click **Voice input**, say “show me maroon kurta max 1500”, confirm the status line reads `Heard: …`. Then reload the page.
7. Do a full silent run once so your clicks are smooth.

> If voice recognition fails on the take, don't stop recording — click the **Changed my mind** preset and keep going. Cut the failed attempt in editing.

---

## Shot list + voiceover

### 0:00–0:15 — Hook
**Screen:** Live counter tab, default request visible.
**Say:**
> “A shopper doesn’t speak in a form. They speak in fragments — and change their mind halfway through. This is an agent that listens word by word, predicts what they want, and shows the right product before the sentence ends.”

### 0:15–0:35 — The problem
**Screen:** Point at the request textarea and the scorecard tab label.
**Say:**
> “The task: commit to the right product as early as possible, never commit to a wrong one, and don’t waste searches. A wrong commit costs a full point, so the agent has to be confident — not just fast.”

### 0:35–1:05 — Corrections and late constraints
**Screen:** Click **Changed my mind** preset. Let the word-by-word replay run.
**Say:**
> “Watch the request stream in one word at a time. It says maroon, size M — then the shopper corrects themselves: ‘oops, XS’. The parser overwrites the old slot, keeps the rest, and holds the commit until the sentence stabilises.”
**Action:** Point at the slot chips updating, the token stream, and the decision box.

### 1:05–1:35 — Voice input (the live moment)
**Screen:** Click **Voice input**. Speak clearly:
> “Show me olive green Strydo hoodie, size M, below fifteen hundred.”

**Say (while it listens):**
> “This is the real interface — a shopkeeper listening to a customer. The transcript appears live, and the agent starts reasoning the moment the words land.”
**Action:** Let it auto-stream. Point at the status line and the final product card.

### 1:35–2:05 — Budget control and the shelf
**Screen:** Switch the search budget between **1**, **2**, and **4**.
**Say:**
> “The agent is budget-aware. With one search it makes zero speculative lookups; with four it searches only when the constraints are stable. Every search is counted, so the policy learns to wait for signal, not noise.”
**Action:** Point at `searches used`, `wasted`, and the shelf card.

### 2:05–2:35 — Scorecard
**Screen:** Click **Scorecard**. Then **Dev ledger** briefly.
**Say:**
> “On 300 dev requests: one hundred percent final accuracy, zero wrong commits, one search per request, zero wasted. Score 43.9 against a 20.0 baseline. And it holds across plain, correction, late-constraint, and Hinglish requests.”
**Action:** Hover the per-tag bars, then click a row in the Dev ledger to replay it.

### 2:35–2:55 — How it works
**Screen:** Back to Live counter, scroll to the decision box / architecture is optional.
**Say:**
> “Under the hood: an incremental bilingual slot parser, a catalogue-grounded vocabulary, a correction guard, and a calibrated commit gate that fires only when the catalogue narrows to one product and the sentence is closed. Precision first, speed second.”

### 2:55–3:00 — Close
**Screen:** Title or the counter.
**Say:**
> “Anticipatory commerce — the shopkeeper who finishes your sentence. Thank you.”

---

## Editing (iMovie or CapCut, 10 minutes)

1. Import the recording.
2. Trim the first and last second of dead air.
3. Cut any failed voice attempt.
4. Add a 2-second title card at the start:
   `AgentX PS1 — Anticipatory Commerce`
5. Optional: lower-third labels at each section (`Corrections`, `Voice`, `Scorecard`).
6. Keep music off, or at 10–15% volume.
7. Export **1080p, H.264, MP4**.

## Upload

- YouTube **Unlisted** (fastest) or Google Drive.
- Set link sharing to “Anyone with the link can view”.
- Put the link in the submission Drive folder with the repo link and abstract.
