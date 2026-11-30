# Architecture Note — Anticipatory Commerce Agent (AgentX PS1)

## 1. Problem & Design Philosophy
In streaming conversational commerce, shoppers specify constraints incrementally, mix English and Hinglish, self-correct mid-sentence (*"size M, oops, XS"*), and append late constraints (*"oh, and in blue"*). Because wrong early commits incur a **−1.0 penalty** while each early word gains at most `+0.6 / N`, the optimal policy is **precision-first anticipation**: extract structured constraints with near-perfect recall, defer searches until high-signal cues stabilize, and commit early only when both catalogue uniqueness and linguistic closure hold.

## 2. System Architecture

```
Word Stream (w_1, w_2, ..., w_t)
   │
   ▼
[1. Incremental Bilingual Slot & Correction Parser]
   ├─ Longest-match multi-word phrases (categories, colours, sizes, brands)
   ├─ English + Hinglish number/budget span parser (e.g., "saadhe teen hazaar", "0.8k")
   ├─ Category-size compatibility pruning (shoes 6-11, jeans 28-36, apparel XS-XXL)
   └─ Correction & tail state flags (pending_correction, incomplete_tail, closing_tail)
   │
   ▼
[2. Budget-Aware Search Scheduler]  (tunable max_searches / AGENTX_MAX_SEARCHES)
   ├─ Per-request filter-tuple cache (prevents redundant tools.search calls)
   └─ Defers speculative search until closing_tail & >=2 active filters (reserves 1 for finish)
   │
   ▼
[3. Calibrated Confidence & Commit Gate]
   ├─ Computes confidence in [0.0, 1.0] from uniqueness (len(hits)==1), slot coverage, and closure
   ├─ Blocks commit whenever pending_correction or incomplete_tail is active
   └─ Commits early iff confidence >= 0.85 and len(hits) == 1
   │
   ▼
[4. Final Verification & Graceful Fallback in finish()]
   └─ Re-uses cached exact search or executes final search with ordered constraint relaxation
```

## 3. Key Technical Components
- **Catalogue-Grounded Schema Initialization (`__init__`)**: Reads `catalogue.csv` once at startup to index all 18 brands and valid category–size mappings (`SIZE_FREE_CATEGORIES`, footwear `6–11`, waist `28–36`, apparel `XS–XXL`). At runtime, all product lookups go exclusively through `tools.search(...)`.
- **Left-to-Right Stateful Parser (`_parse`)**: Normalizes tokens without destroying currency markers (`₹`, `rs`, `k`) or clause punctuation. Greedy longest-phrase matching handles multi-word values (*"navy blue"*, *"hooded sweatshirt"*, *"extra large"*, *"Kesar Loom"*) while later assignments cleanly overwrite earlier values on self-corrections (*"oops"*, *"sorry"*, *"make that"*, *"nahi"*, *"matlab"*).
- **Lookahead Guard on Ambiguous Prepositions**: Distinguishes `"for under <price>"` from closing phrases like `"for a wedding"` by checking `max_price` state and the following token before setting `closing_tail`.
- **Tunable Search Budget**: Controlled via `max_searches` (or `AGENTX_MAX_SEARCHES`). When `max_searches=1`, the agent executes zero speculative searches (`SCORE 40.0`, `0.00` wasted searches). By default (`max_searches=4`), caching + closure-gated search achieves **1.00 searches/request (`0.00` wasted)** across `dev.jsonl`.

## 4. Measured Performance on `dev.jsonl` (300 Requests)
| Metric | Reference Baseline | Our Agent (`agent.py`) |
|---|---:|---:|
| **Accuracy** | 0.527 | **1.000** |
| **Wrong Commits** | 0 | **0** |
| **Earliness** | 0.0% (0.00 words) | **6.5% (0.93 words)** |
| **Searches / Request** | 1.53 (wasted 0.53) | **1.00 (wasted 0.00)** |
| **Latency** | 0.00 ms/word | **~0.12 ms/word** (p95 ≤ 0.42 ms) |
| **Overall SCORE** | 20.0 | **43.9** |

Tag breakdown: `plain` **44.4** (1.000 acc), `correction` **43.6** (1.000 acc), `late_constraint` **43.0** (1.000 acc), `code_mixed` **42.9** (1.000 acc).
