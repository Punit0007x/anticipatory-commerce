# Round 1 Abstract — Anticipatory Commerce Agent (AgentX PS1)

## Build Summary
We built a zero-dependency, streaming anticipatory shopping agent (`agent.py`) that predicts structured shopper filters (`category`, `colour`, `size`, `brand`, `max_price`) word-by-word, manages search budgets efficiently, handles mid-request corrections and late constraints, and commits to a product early only when catalogue uniqueness and conversational stability are jointly satisfied. Tested on the 300-request `dev.jsonl` benchmark, our agent achieves **100.0% final accuracy** (vs. 52.7% baseline), **0 wrong commits**, **1.00 searches/request (0.00 wasted searches)**, **~0.12 ms/word latency (p95 under 0.5 ms)**, and an overall **SCORE of 43.9** (more than 2.1× the baseline score of 20.0), with **100% accuracy** across all tags (`plain`, `correction`, `late_constraint`, and Hindi–English `code_mixed`).

## Innovation
1. **Precision-First Calibrated Commit Gate:** Because a wrong commit incurs a `-1.0` penalty (equivalent to ~11 early commits), our agent combines exact catalogue uniqueness (`len(hits) == 1`) with an explicit linguistic state machine tracking `pending_correction`, `incomplete_tail`, and `closing_tail` cues—preventing premature commits during self-corrections (*"size M, oops, XS"*) or late additions (*"oh, and in blue"*).
2. **Bilingual English + Hinglish Incremental Parser:** A single-pass greedy phrase and compound-number parser resolves English and Hinglish synonyms, sizes, and budgets (*"saadhe teen hazaar"*, *"pandrah sau"*, *"0.8k"*, *"kaala"*, *"gulabi"*, *"runners"*, *"floaters"*) while pruning incompatible category–size combinations in real time.
3. **Budget-Aware Cached Search & Voice Demo:** A per-request filter cache and tunable `max_searches` (`AGENTX_MAX_SEARCHES`) parameter eliminate redundant queries, while `demo_server.py` provides an interactive word-by-word visualizer with browser Web Speech API voice-to-text integration.

## Impact
In real e-commerce and voice-assistant checkouts, waiting until the end of a query introduces search latency and forces users to repeat constraints. Anticipating intent mid-utterance—without showing wrong products—reduces end-to-end fulfillment latency, eliminates wasted backend queries (1.00 search/request vs. 1.53 baseline), and supports India's multilingual code-mixed shoppers seamlessly.

## Cost Estimate & Scalability
Because our core agent runs purely in Python standard library without calling external LLM APIs at inference time:
- **Inference API Cost:** **$0.00 per million requests** (zero GPU or external LLM token spend).
- **Compute Footprint:** **~0.12 ms/word** (p95 under 0.5 ms across runs) on standard CPU, enabling **>500 requests/second per core** with under 25 MB of memory.
- **Operational Savings:** Eliminating wasted speculative searches cuts catalogue search load by **34.6%** relative to the baseline (1.00 vs. 1.53 searches/request). For production deployment on larger catalogues (100K+ SKUs), the same slot-parser and commit-gate architecture plugs directly in front of an existing vector/BM25 search service with sub-millisecond overhead.
