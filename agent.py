"""Anticipatory Commerce Agent for AgentX (Techfest IIT Bombay 2026-27, PS1).

Architecture:
1. Catalogue-grounded vocabulary & category-size schema built at initialization.
2. Incremental left-to-right English + Hinglish slot, budget, and correction parser.
3. Budget-aware early search scheduler (tunable `max_searches` / `AGENTX_MAX_SEARCHES`).
4. Calibrated commit gate that fires only when the catalogue narrows to 1 unique
   product, no correction/incomplete phrase is active, and wrap-up/closing cues confirm
   the request constraints have stabilized.
"""
import os
import re
from pathlib import Path

from search import load_catalogue

CATALOGUE_PATH = Path(__file__).with_name("catalogue.csv")
SIZE_FREE_CATEGORIES = {"backpacks", "caps", "headphones", "wallets", "watches"}

# General English + Hinglish category synonyms -> canonical catalogue category
CATEGORY_SYNONYMS = {
    "running shoes": "running shoes",
    "running shoe": "running shoes",
    "running sneakers": "running shoes",
    "running sneaker": "running shoes",
    "jogging shoes": "running shoes",
    "jogging shoe": "running shoes",
    "sports shoes": "running shoes",
    "runners": "running shoes",
    "runner": "running shoes",
    "casual sneakers": "sneakers",
    "casual sneaker": "sneakers",
    "casual shoes": "sneakers",
    "casual shoe": "sneakers",
    "sneakers": "sneakers",
    "sneaker": "sneakers",
    "trainers": "sneakers",
    "sandals": "sandals",
    "sandal": "sandals",
    "slides": "sandals",
    "slide": "sandals",
    "floaters": "sandals",
    "floater": "sandals",
    "slippers": "sandals",
    "flip flops": "sandals",
    "chappal": "sandals",
    "chappals": "sandals",
    "t-shirts": "t-shirts",
    "t-shirt": "t-shirts",
    "tshirts": "t-shirts",
    "tshirt": "t-shirts",
    "t shirts": "t-shirts",
    "t shirt": "t-shirts",
    "tees": "t-shirts",
    "tee": "t-shirts",
    "casual shirt": "shirts",
    "formal shirt": "shirts",
    "shirts": "shirts",
    "shirt": "shirts",
    "pair of jeans": "jeans",
    "jeans": "jeans",
    "denims": "jeans",
    "denim": "jeans",
    "hooded sweatshirt": "hoodies",
    "hooded sweatshirts": "hoodies",
    "sweatshirt": "hoodies",
    "sweatshirts": "hoodies",
    "hoodies": "hoodies",
    "hoodie": "hoodies",
    "jackets": "jackets",
    "jacket": "jackets",
    "track pants": "track pants",
    "track pant": "track pants",
    "trackpants": "track pants",
    "trackpant": "track pants",
    "joggers": "track pants",
    "jogger": "track pants",
    "sweatpants": "track pants",
    "lowers": "track pants",
    "kurtas": "kurtas",
    "kurta": "kurtas",
    "kurti": "kurtas",
    "dresses": "dresses",
    "dress": "dresses",
    "backpacks": "backpacks",
    "backpack": "backpacks",
    "bag pack": "backpacks",
    "bagpack": "backpacks",
    "rucksack": "backpacks",
    "rucksacks": "backpacks",
    "caps": "caps",
    "cap": "caps",
    "hat": "caps",
    "headphones": "headphones",
    "headphone": "headphones",
    "headset": "headphones",
    "headsets": "headphones",
    "earphones": "headphones",
    "wallets": "wallets",
    "wallet": "wallets",
    "purse": "wallets",
    "wrist watch": "watches",
    "wrist watches": "watches",
    "wristwatch": "watches",
    "wristwatches": "watches",
    "watches": "watches",
    "watch": "watches",
}

# General English + Hinglish colour synonyms -> canonical catalogue colour
COLOUR_SYNONYMS = {
    "navy blue": "navy",
    "dark blue": "navy",
    "navy": "navy",
    "olive green": "olive",
    "army green": "olive",
    "olive": "olive",
    "gray": "grey",
    "grey": "grey",
    "charcoal": "grey",
    "golden": "gold",
    "sunehra": "gold",
    "gold": "gold",
    "silver": "silver",
    "chandi": "silver",
    "beige": "beige",
    "cream": "beige",
    "off white": "beige",
    "black": "black",
    "kaala": "black",
    "kala": "black",
    "blue": "blue",
    "neela": "blue",
    "nila": "blue",
    "brown": "brown",
    "bhura": "brown",
    "bhoora": "brown",
    "green": "green",
    "hara": "green",
    "maroon": "maroon",
    "burgundy": "maroon",
    "wine": "maroon",
    "pink": "pink",
    "gulabi": "pink",
    "red": "red",
    "laal": "red",
    "lal": "red",
    "tan": "tan",
    "khaki": "tan",
    "camel": "tan",
    "white": "white",
    "safed": "white",
    "yellow": "yellow",
    "peela": "yellow",
    "pila": "yellow",
}

SIZE_PHRASES = {
    "extra extra large": "XXL",
    "double extra large": "XXL",
    "double xl": "XXL",
    "2xl": "XXL",
    "xxl": "XXL",
    "extra large": "XL",
    "xl": "XL",
    "extra small": "XS",
    "xs": "XS",
    "small": "S",
    "medium": "M",
    "large": "L",
}

SINGLE_LETTER_SIZES = {"s": "S", "m": "M", "l": "L"}

ONES = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
    "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
    "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19,
    # Hinglish
    "ek": 1, "do": 2, "teen": 3, "char": 4, "chaar": 4, "paanch": 5, "panch": 5,
    "chhe": 6, "che": 6, "saat": 7, "aath": 8, "nau": 9, "das": 10,
    "gyarah": 11, "barah": 12, "terah": 13, "chaudah": 14, "pandrah": 15,
    "solah": 16, "satrah": 17, "atharah": 18, "unnis": 19, "bees": 20, "pachees": 25,
}
TENS = {
    "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50,
    "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90,
    "tees": 30, "chalis": 40, "pachas": 50, "saath": 60, "sattar": 70, "assi": 80, "nabbe": 90,
}
HALF_WORDS = {"dedh": 1.5, "dhai": 2.5}
MULTIPLIERS = {"hundred": 100, "sau": 100, "thousand": 1000, "hazaar": 1000, "hazar": 1000}

PRICE_CUES = {
    "under", "below", "less", "than", "within", "max", "maximum", "up", "to",
    "upto", "not", "more", "budget", "around", "rs", "rupees", "rupaye", "inr",
    "tak", "andar", "kam", "neeche",
}

SIZE_CUES = {"size", "uk", "waist", "number"}

CORRECTION_PHRASES = (
    ("no", "change", "that", "to"),
    ("change", "that", "to"),
    ("change", "it", "to"),
    ("switch", "to"),
    ("no", "no"),
    ("no", "wait"),
    ("wait", "i", "meant"),
    ("sorry", "i", "meant"),
    ("i", "meant"),
    ("i", "mean"),
    ("make", "that"),
    ("make", "it"),
    ("or", "rather"),
    ("mera", "matlab"),
    ("oops",),
    ("sorry",),
    ("wait",),
    ("actually",),
    ("nahi",),
    ("nahin",),
    ("matlab",),
)

CLOSING_CUES = {
    "for", "if", "as", "nothing", "need", "please", "pls", "plz",
    "thanks", "thank", "chahiye", "milega", "hai", "available",
}


def _norm_tok(raw):
    """Lowercase and strip surrounding punctuation except ₹ and internal dots/hyphens."""
    s = raw.lower().strip()
    return re.sub(r"^[,.;:!?\"'()]+|[,.;:!?\"'()]+$", "", s)


def _parse_numeric_token(tok):
    """Parse tokens like '1500', '1,500', '₹1,500', '1.5k' -> (val, is_explicit_price)."""
    t = tok.lower().replace(",", "")
    explicit_currency = t.startswith("₹") or t.startswith("rs")
    t = t.lstrip("₹")
    if t.startswith("rs."):
        t = t[3:]
    elif t.startswith("rs") and len(t) > 2 and t[2].isdigit():
        t = t[2:]
    m = re.fullmatch(r"(\d+(?:\.\d+)?)(k?)", t)
    if not m:
        return None, False
    num = float(m.group(1))
    has_k = m.group(2) == "k"
    if has_k:
        num *= 1000
    val = int(round(num))
    return val, (explicit_currency or has_k or val >= 100)


class Agent:
    """Incremental anticipatory shopping agent."""

    def __init__(self, tools, catalogue_path=CATALOGUE_PATH, max_searches=None, commit_threshold=0.85):
        self.tools = tools
        env_max = os.environ.get("AGENTX_MAX_SEARCHES")
        self.max_searches = int(env_max) if env_max else (max_searches if max_searches is not None else 4)
        self.commit_threshold = commit_threshold

        cat = load_catalogue(catalogue_path)
        self.brands = {p["brand"].lower(): p["brand"] for p in cat if p["brand"]}
        self.cat_sizes = {}
        for p in cat:
            c = p["category"].lower()
            self.cat_sizes.setdefault(c, set())
            if p["size"]:
                self.cat_sizes[c].add(p["size"].upper())

        self.phrase_table = []
        for phrase, canon in CATEGORY_SYNONYMS.items():
            self.phrase_table.append((tuple(phrase.split()), "category", canon))
        for phrase, canon in COLOUR_SYNONYMS.items():
            self.phrase_table.append((tuple(phrase.split()), "colour", canon))
        for phrase, canon in SIZE_PHRASES.items():
            self.phrase_table.append((tuple(phrase.split()), "size", canon))
        for brand_lower, canon in self.brands.items():
            self.phrase_table.append((tuple(brand_lower.split()), "brand", canon))
        self.phrase_table.sort(key=lambda x: len(x[0]), reverse=True)
        self.max_phrase_len = max(len(x[0]) for x in self.phrase_table)

    def start(self, request_id):
        self.request_id = request_id
        self.raw_words = []
        self.search_cache = {}
        self.last_hits = []
        self.searches_used = 0
        self.committed_id = None

    def _parse_number_span(self, toks, i):
        """Parse multi-word English or Hinglish numbers starting at index i."""
        n = len(toks)
        t0 = toks[i]

        val, exp_price = _parse_numeric_token(t0)
        if val is not None:
            j = i + 1
            if j < n and toks[j] in MULTIPLIERS:
                val *= MULTIPLIERS[toks[j]]
                j += 1
                exp_price = True
            return val, j, exp_price

        if t0 in {"saadhe", "sava"} and i + 1 < n and (toks[i + 1] in ONES or toks[i + 1] == "saath"):
            offset = 0.5 if t0 == "saadhe" else 0.25
            base_num = 7 if toks[i + 1] == "saath" else ONES[toks[i + 1]]
            current = base_num + offset
            j = i + 2
            used_mult = False
            total = 0
            if j < n and toks[j] in MULTIPLIERS:
                total += current * MULTIPLIERS[toks[j]]
                current = 0
                j += 1
                used_mult = True
            return int(round(total + current)), j, used_mult

        if t0 in HALF_WORDS:
            current = HALF_WORDS[t0]
            j = i + 1
            used_mult = False
            total = 0
            if j < n and toks[j] in MULTIPLIERS:
                total += current * MULTIPLIERS[toks[j]]
                current = 0
                j += 1
                used_mult = True
            return int(round(total + current)), j, used_mult

        j = i
        total = 0
        current = 0
        used_mult = False
        matched = False

        while j < n:
            if j > i and self.raw_words[j - 1].endswith((".", ",", ";", "!", "?")):
                break
            w = toks[j]
            if w == "one" and j + 1 < n and toks[j + 1] == "more":
                break
            if w in TENS:
                current += TENS[w]
                matched = True
                j += 1
            elif w in ONES:
                if used_mult and total % 1000 != 0 and ONES[w] < 10:
                    break
                current += ONES[w]
                matched = True
                j += 1
            elif w in MULTIPLIERS and matched:
                mult = MULTIPLIERS[w]
                total += (current if current > 0 else 1) * mult
                current = 0
                used_mult = True
                j += 1
            else:
                break

        if not matched:
            return None, i, False
        return int(round(total + current)), j, used_mult

    def _parse(self):
        """Parse all words observed so far into filters + gate signals."""
        raw = self.raw_words
        toks = [_norm_tok(w) for w in raw]
        n = len(toks)
        filters = {"category": None, "colour": None, "size": None, "brand": None, "max_price": None}
        last_update_idx = -1
        last_corr_end = -1
        saw_closing_after_content = False

        i = 0
        while i < n:
            t = toks[i]
            if not t:
                i += 1
                continue

            if t == "no" and not (i + 1 < n and toks[i + 1] == "more"):
                matched_corr = False
                for cp in CORRECTION_PHRASES:
                    L = len(cp)
                    if i + L <= n and tuple(toks[i:i + L]) == cp:
                        last_corr_end = i + L - 1
                        i += L
                        matched_corr = True
                        break
                if matched_corr:
                    continue
                if raw[i].endswith(","):
                    last_corr_end = i
                    i += 1
                    continue

            matched_corr = False
            for cp in CORRECTION_PHRASES:
                L = len(cp)
                if i + L <= n and tuple(toks[i:i + L]) == cp:
                    last_corr_end = i + L - 1
                    i += L
                    matched_corr = True
                    break
            if matched_corr:
                continue

            matched_phrase = False
            for L in range(min(self.max_phrase_len, n - i), 0, -1):
                seg = tuple(toks[i:i + L])
                for phrase_tup, field, canon in self.phrase_table:
                    if len(phrase_tup) == L and seg == phrase_tup:
                        if field == "category" and filters["category"] != canon:
                            valid = self.cat_sizes.get(canon, set())
                            if filters["size"] and filters["size"] not in valid:
                                filters["size"] = None
                        filters[field] = canon
                        last_update_idx = i + L - 1
                        i += L
                        matched_phrase = True
                        break
                if matched_phrase:
                    break
            if matched_phrase:
                continue

            if t in SINGLE_LETTER_SIZES:
                cand = SINGLE_LETTER_SIZES[t]
                cat = filters["category"]
                if cat is None or cand in self.cat_sizes.get(cat, set()):
                    filters["size"] = cand
                    last_update_idx = i
                i += 1
                continue

            val, next_i, exp_price = self._parse_number_span(toks, i)
            if val is not None:
                prev_tok = toks[i - 1] if i > 0 else ""
                prev2_tok = toks[i - 2] if i > 1 else ""
                next_tok = toks[next_i] if next_i < n else ""

                is_size_ctx = (prev_tok in SIZE_CUES) or (next_tok in SIZE_CUES) or (prev2_tok == "size")
                is_price_ctx = (
                    exp_price
                    or prev_tok in PRICE_CUES
                    or prev2_tok in PRICE_CUES
                    or next_tok in {"tak", "ke", "se", "rupees", "rupaye", "rs"}
                )

                if val >= 100 or exp_price:
                    if is_price_ctx or val >= 100:
                        filters["max_price"] = val
                        last_update_idx = next_i - 1
                elif is_size_ctx or (6 <= val <= 36):
                    sval = str(val)
                    cat = filters["category"]
                    if cat is None or sval in self.cat_sizes.get(cat, set()):
                        filters["size"] = sval
                        last_update_idx = next_i - 1
                i = next_i
                continue

            if t in CLOSING_CUES and filters["category"] is not None:
                has_secondary = any(
                    filters[k] is not None for k in ("colour", "size", "brand")
                )
                if t == "for":
                    # If max_price is already known, "for" starts a closing occasion ("for office", "for my dad").
                    # Otherwise wait 1 token so "for under 1500" isn't mistaken for closing.
                    if has_secondary:
                        if i + 1 < n:
                            if toks[i + 1] not in {"under", "below", "less", "around", "rs"} and not toks[i + 1].startswith("₹"):
                                saw_closing_after_content = True
                        elif filters["max_price"] is not None:
                            saw_closing_after_content = True
                elif has_secondary:
                    saw_closing_after_content = True
            if t == "dikhao" and i >= 3 and filters["category"] is not None:
                saw_closing_after_content = True

            i += 1

        last_tok = toks[-1] if n > 0 else ""
        pending_correction = last_corr_end >= last_update_idx and last_corr_end != -1
        incomplete_tail = (not saw_closing_after_content) and last_tok in (
            set(ONES) | set(TENS) | set(HALF_WORDS) | PRICE_CUES | SIZE_CUES
            | {"in", "by", "from", "only", "the", "a", "an", "extra", "double",
               "make", "change", "that", "it", "mean", "meant", "rather", "or",
               "oops", "sorry", "wait", "actually", "nahi", "nahin", "matlab",
               "and", "also", "oh", "aur", "saadhe", "sava", "running", "jogging",
               "casual", "hooded", "track", "wrist", "bag", "pair", "of"}
        )

        return filters, {
            "pending_correction": pending_correction,
            "incomplete_tail": incomplete_tail,
            "closing_tail": saw_closing_after_content,
            "last_update_idx": last_update_idx,
        }

    def _cached_search(self, query_text, clean_filters, k=5):
        key = tuple(sorted(clean_filters.items()))
        if key in self.search_cache:
            return self.search_cache[key]
        if self.searches_used >= self.max_searches:
            return self.last_hits
        self.searches_used += 1
        hits = self.tools.search(query_text, clean_filters, k=k)
        self.search_cache[key] = hits
        self.last_hits = hits
        return hits

    def _compute_confidence(self, filters, state, hits):
        """Compute calibrated confidence in [0.0, 1.0] for early commit decision."""
        if not hits or state["pending_correction"] or state["incomplete_tail"]:
            return 0.0

        cat = filters.get("category")
        size_ok = (cat in SIZE_FREE_CATEGORIES) or (filters.get("size") is not None)
        n_active = sum(1 for v in filters.values() if v is not None)

        if len(hits) == 1:
            conf = 0.45
            if cat is not None:
                conf += 0.10
            if filters.get("colour") is not None:
                conf += 0.10
            if size_ok:
                conf += 0.15
            if state["closing_tail"]:
                conf += 0.25
            return min(1.0, round(conf, 3))

        return min(0.40, 0.10 * n_active)

    def observe(self, word):
        self.raw_words.append(word)
        filters, state = self._parse()
        clean = {k: v for k, v in filters.items() if v is not None}

        conf = 0.0
        out = {"filters": filters, "confidence": conf}

        # Preserve 1 search for finish() if max_searches > 1
        search_budget_left = (self.max_searches - 1) - self.searches_used
        if (
            state["closing_tail"]
            and not state["pending_correction"]
            and len(clean) >= 2
            and (search_budget_left > 0 or tuple(sorted(clean.items())) in self.search_cache)
        ):
            hits = self._cached_search(" ".join(self.raw_words), clean, k=5)
            conf = self._compute_confidence(filters, state, hits)
            out["confidence"] = conf
            if conf >= self.commit_threshold and len(hits) == 1:
                pid = hits[0]["product_id"]
                if pid != self.committed_id:
                    self.committed_id = pid
                    out["commit"] = pid
        return out

    def finish(self):
        filters, _ = self._parse()
        clean = {k: v for k, v in filters.items() if v is not None}
        query_text = " ".join(self.raw_words)

        key = tuple(sorted(clean.items()))
        if key in self.search_cache:
            hits = self.search_cache[key]
        else:
            hits = self._cached_search(query_text, clean, k=5) if self.searches_used < self.max_searches else self.tools.search(query_text, clean, k=5)

        if hits:
            return hits[0]["product_id"]

        # Graceful filter relaxation if over-constrained
        for drop in ("max_price", "size", "brand", "colour", "category"):
            if drop in clean:
                relaxed = dict(clean)
                relaxed.pop(drop)
                rkey = tuple(sorted(relaxed.items()))
                if rkey in self.search_cache:
                    hits = self.search_cache[rkey]
                else:
                    hits = self.tools.search(query_text, relaxed, k=5)
                    self.search_cache[rkey] = hits
                if hits:
                    return hits[0]["product_id"]
        hits = self.tools.search(query_text, {}, k=1)
        return hits[0]["product_id"] if hits else None
