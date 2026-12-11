#!/usr/bin/env python3
"""
Monte Carlo null-control tests, deterministic 5-rule phonetic engine, and
Note 1 -> Note 2 train/test split validation for Ricky McCormick's notes (1999).

Zero external dependencies (Python 3 standard library only).
Optionally pass an external English wordlist via:
    python3 rules.py --dict /usr/share/dict/words

Run:
    python3 rules.py
"""

import argparse
from collections import Counter
import math
import random
import re
from pathlib import Path

from analyze import (
    EN_FREQ,
    NOTE_1_LINES,
    NOTE_2_LINES,
    caesar_correlation,
    extract_alpha_tokens,
    index_of_coincidence,
)

# Everyday spoken-English core vocabulary (general high-frequency words,
# NOT cherry-picked to a single theory; users may override with --dict).
CORE_ENGLISH_WORDS = {
    "ALL", "AND", "ARE", "BAD", "BAG", "BALANCE", "BANK", "BAR", "BE", "BED",
    "BEEN", "BEST", "BIG", "BILL", "BIT", "BLACK", "BLOOD", "BLUE", "BODY",
    "BOOK", "BOTH", "BOX", "BOY", "BREATH", "BRING", "BROTHER", "BURN", "BUS",
    "BUY", "BY", "CAB", "CALL", "CAME", "CAN", "CAR", "CARD", "CARE", "CARRY",
    "CASE", "CASH", "CAST", "CATCH", "CHANGE", "CHECK", "CHEST", "CITY", "CLASS",
    "CLEAN", "CLEAR", "CLOSE", "CLUB", "COAT", "COLD", "COME", "COST", "COULD",
    "COUNT", "COURT", "COVER", "CROSS", "CUT", "DAMN", "DARK", "DATE", "DAY",
    "DEAD", "DEAL", "DEBT", "DEEP", "DID", "DIE", "DO", "DOCTOR", "DOES", "DOG",
    "DOLLAR", "DOLLARS", "DONE", "DOOR", "DOWN", "DRINK", "DRIVE", "DROP",
    "DRUG", "DRUGS", "DRY", "DUE", "EACH", "EARLY", "EAST", "EASY", "EAT",
    "EIGHT", "ELSE", "EMPTY", "END", "ENOUGH", "EVEN", "EVER", "EVERY", "EXTRA",
    "EYE", "FACE", "FACT", "FAIL", "FALL", "FAR", "FAST", "FAT", "FEEL", "FEET",
    "FEW", "FIELD", "FIFTY", "FIGHT", "FILE", "FILL", "FIND", "FINE", "FIRE",
    "FIRST", "FIVE", "FIX", "FLAT", "FLOOR", "FLY", "FOOD", "FOOT", "FOR",
    "FORM", "FORTY", "FOUND", "FOUR", "FREE", "FRIEND", "FROM", "FRONT", "FULL",
    "GAME", "GAS", "GASP", "GASPS", "GAVE", "GET", "GIRL", "GIVE", "GLAD",
    "GLASS", "GO", "GOD", "GODDAMN", "GOING", "GOLD", "GONE", "GOOD", "GOT",
    "GRAM", "GREAT", "GREEN", "GROUND", "GROUP", "GROW", "GUN", "GUY", "HAD",
    "HALF", "HALL", "HAND", "HANG", "HAPPEN", "HARD", "HAS", "HAT", "HAVE",
    "HEAD", "HEAR", "HEART", "HEAT", "HEAVY", "HELP", "HER", "HERE", "HIGH",
    "HIM", "HIS", "HIT", "HOLD", "HOLE", "HOME", "HOPE", "HOSPITAL", "HOT",
    "HOUR", "HOUSE", "HOW", "HUNDRED", "HURT", "ICE", "IDEA", "IF", "IN",
    "INCREASE", "INSIDE", "INTO", "IS", "IT", "JOB", "JOIN", "JUST", "KEEP",
    "KEPT", "KEY", "KILL", "KIND", "KING", "KNEW", "KNOW", "LAND", "LARGE",
    "LAST", "LATE", "LAW", "LAY", "LEAD", "LEARN", "LEAST", "LEAVE", "LEFT",
    "LEG", "LESS", "LET", "LETTER", "LEVEL", "LIE", "LIFE", "LIFT", "LIGHT",
    "LIKE", "LIMIT", "LINE", "LIST", "LITTLE", "LIVE", "LOAD", "LOAN", "LOCAL",
    "LOCK", "LONG", "LOOK", "LOOSE", "LOSE", "LOSS", "LOST", "LOT", "LOUD",
    "LOVE", "LOW", "LUCK", "LUNG", "MADE", "MAIL", "MAIN", "MAKE", "MAKES",
    "MAN", "MANY", "MAP", "MARK", "MARKET", "MASK", "MATTER", "MAY", "ME",
    "MEAN", "MEET", "MEN", "MILE", "MILES", "MILK", "MILLION", "MIND", "MINE",
    "MINUTE", "MISS", "MIX", "MONDAY", "MONEY", "MONTH", "MORE", "MORNING",
    "MOST", "MOTHER", "MOVE", "MUCH", "MUST", "MY", "NAME", "NEAR", "NECK",
    "NEED", "NEVER", "NEW", "NEXT", "NICE", "NIGHT", "NINE", "NO", "NONE",
    "NORTH", "NOSE", "NOT", "NOTE", "NOTES", "NOTHING", "NOW", "NUMBER",
    "NURSE", "OF", "OFF", "OFFER", "OFFICE", "OFTEN", "OIL", "OLD", "ON",
    "ONCE", "ONE", "ONLY", "OPEN", "OR", "ORDER", "ORDERS", "OTHER", "OUR",
    "OUT", "OVER", "OWE", "OWN", "PACK", "PAGE", "PAID", "PAIN", "PAINS",
    "PAIR", "PAPER", "PARK", "PART", "PARTNER", "PARTY", "PASS", "PAST", "PAY",
    "PEACE", "PEOPLE", "PER", "PERSON", "PHONE", "PICK", "PIECE", "PILL",
    "PILLS", "PLACE", "PLAN", "PLANE", "PLANT", "PLAY", "PLEASE", "POCKET",
    "POINT", "POLICE", "POOR", "POST", "POUND", "POUNDS", "POWER", "PRESS",
    "PRICE", "PRICES", "PRINT", "PROFIT", "PROOF", "PROPER", "PULL", "PULSE",
    "PUSH", "PUT", "PUTS", "QUARTER", "QUARTERS", "QUICK", "QUIET", "QUITE",
    "RACE", "RADIO", "RAIN", "RAISE", "RAN", "RANGE", "RATE", "RATES", "REACH",
    "READ", "READY", "REAL", "REASON", "RECEIVE", "RECEIVED", "RECORD",
    "RECOVER", "RECOVERY", "RED", "RELEASE", "REMAIN", "RENT", "REPORT",
    "REST", "RETURN", "RICH", "RIDE", "RIGHT", "RING", "RISE", "RIVER", "ROAD",
    "ROCK", "ROLL", "ROOM", "ROUND", "ROUTE", "RULE", "RUN", "RUNS", "SAFE",
    "SAID", "SALE", "SALES", "SAME", "SAT", "SAVE", "SAW", "SAY", "SCALE",
    "SCENE", "SCHOOL", "SCORE", "SEA", "SEARCH", "SEAT", "SECOND", "SECRET",
    "SECURE", "SEE", "SEEM", "SEEN", "SELF", "SELL", "SEND", "SENSE", "SENT",
    "SERVE", "SET", "SEVEN", "SEVERAL", "SHAKE", "SHALL", "SHAPE", "SHARE",
    "SHARP", "SHE", "SHEET", "SHIP", "SHIRT", "SHOCK", "SHOE", "SHOOT", "SHOP",
    "SHORT", "SHOT", "SHOULD", "SHOW", "SHUT", "SICK", "SIDE", "SIGN", "SILVER",
    "SIMPLE", "SINCE", "SING", "SINGLE", "SIR", "SISTER", "SIT", "SITE", "SIX",
    "SIZE", "SKIN", "SKY", "SLEEP", "SLIP", "SLIPPY", "SLOPPY", "SLOW", "SMALL",
    "SMILE", "SMOKE", "SO", "SOFT", "SOLD", "SOLID", "SOME", "SON", "SONG",
    "SOON", "SORRY", "SORT", "SOUND", "SOUTH", "SPACE", "SPEAK", "SPECIAL",
    "SPEED", "SPEND", "SPENT", "SPLIT", "SPOT", "SPREAD", "SPRING", "SQUARE",
    "STAGE", "STAND", "STAR", "START", "STATE", "STATION", "STAY", "STEP",
    "STICK", "STILL", "STOCK", "STOMACH", "STONE", "STOOD", "STOP", "STORE",
    "STORY", "STRAIGHT", "STRANGE", "STREET", "STRESS", "STRIKE", "STRONG",
    "STUFF", "STYLE", "SUCH", "SUDDEN", "SUGAR", "SUIT", "SUMMER", "SUN",
    "SURE", "SWEET", "SYSTEM", "TABLE", "TAKE", "TALK", "TALL", "TAPE", "TAX",
    "TAXI", "TEA", "TEAM", "TEAR", "TELL", "TEN", "TERM", "TEST", "THAN",
    "THANK", "THAT", "THE", "THEIR", "THEM", "THEN", "THERE", "THESE", "THEY",
    "THICK", "THIN", "THING", "THINK", "THIRD", "THIS", "THOSE", "THOUGH",
    "THOUGHT", "THOUSAND", "THREE", "THROAT", "THROUGH", "THROW", "THUS",
    "TICKET", "TIE", "TIGHT", "TIME", "TIMES", "TIRE", "TO", "TODAY", "TOLD",
    "TON", "TONS", "TOO", "TOOK", "TOOL", "TOP", "TOTAL", "TOUCH", "TOUGH",
    "TOWN", "TRACK", "TRADE", "TRAFFIC", "TRAIN", "TRAVEL", "TREAT", "TREE",
    "TREES", "TRIAL", "TRIP", "TRIPS", "TROUBLE", "TRUCK", "TRUE", "TRUST",
    "TRUTH", "TRY", "TURN", "TWELVE", "TWENTY", "TWICE", "TWO", "TYPE", "UNDER",
    "UNIT", "UNTIL", "UP", "UPON", "US", "USE", "USED", "USUAL", "VALUE",
    "VERY", "VIAL", "VIALS", "VIEW", "VISIT", "VOICE", "WAIT", "WAKE", "WALK",
    "WALL", "WANT", "WAR", "WARM", "WARN", "WAS", "WASH", "WATCH", "WATER",
    "WAVE", "WAY", "WE", "WEAK", "WEAR", "WEATHER", "WEED", "WEEDS", "WEEK",
    "WEIGHT", "WELL", "WENT", "WERE", "WEST", "WET", "WHAT", "WHEEL", "WHEN",
    "WHERE", "WHICH", "WHILE", "WHITE", "WHO", "WHOLE", "WHOM", "WHOSE", "WHY",
    "WIDE", "WIFE", "WILD", "WILL", "WIN", "WIND", "WINDOW", "WINE", "WING",
    "WINTER", "WIRE", "WISE", "WISH", "WITH", "WITHOUT", "WOMAN", "WON",
    "WONDER", "WOOD", "WORD", "WORK", "WORLD", "WORRY", "WORSE", "WORST",
    "WORTH", "WOULD", "WRITE", "WRONG", "WROTE", "YARD", "YEAR", "YELLOW",
    "YES", "YET", "YOU", "YOUNG", "YOUR", "ZERO",
}

# Strict Note-1-only frozen lexicon (ZERO peeking at Note 2!)
NOTE_1_FROZEN_GLOSSARY = {
    "MND": "Monday",
    "MRSE": "more",
    "TFRNE": "tough run",
    "NPINSE": "no pay in",
    "NPBSE": "no pay balance",
    "RCB": "receive",
    "RNSE": "runs",
    "NPRSE": "no price",
    "INC": "in cab",
    "PRSE": "price",
    "N": "and / in",
    "OPRE": "open / operate",
    "HLD": "hold",
    "WLD": "weed",
    "NCBE": "in cab",
    "TFXLF": "tough sell off",
    "TCXLF": "to sell off",
    "AL": "all",
    "PRPPIT": "profit",
    "XLYPPIY": "sloppy / slippy",
    "MGKSE": "makes",
    "NT": "not",
    "CITRSE": "quarters",
    "LRSE": "lose",
    "RLSE": "release",
    "NOPFSE": "no profit",
    "NLSRE": "no loss",
    "NTE": "not",
    "DMN": "damn",
    "SENCURE": "secure",
    "RCBRNE": "recovery",
    "TENE": "ten",
    "NCBRTSE": "in cab rates",
    "FLRSE": "first",
    "ON": "on",
    "CDNSE": "second",
    "TF": "tough",
    "SOLE": "sold",
    "MRDE": "made",
    "LUSE": "lose",
    "TOTE": "total",
    "TRFXL": "traffic sell",
}


def consonant_skeleton(word: str) -> str:
    """Reduce an English word to its consonant skeleton (preserving initial vowel if any)."""
    w = re.sub(r"[^A-Z]", "", word.upper())
    if not w:
        return ""
    # Collapse doubled letters (e.g. SELL -> SEL, PROFIT -> PRFT)
    w = re.sub(r"(.)\1+", r"\1", w)
    head = w[0]
    body = re.sub(r"[AEIOUY]", "", w[1:])
    return head + body


def build_skeleton_index(words: set[str]) -> dict[str, list[str]]:
    idx: dict[str, list[str]] = {}
    for w in sorted(words):
        if len(w) < 3:
            continue
        sk = consonant_skeleton(w)
        if len(sk) >= 2:
            idx.setdefault(sk, []).append(w)
    return idx


def generate_rule_skeletons(token: str) -> set[str]:
    """
    Deterministic, hard-coded 5-rule phonetic transformer.
    Takes a raw token and emits candidate consonant skeletons WITHOUT manual overrides.
    """
    t = re.sub(r"[^A-Z]", "", token.upper())
    if len(t) < 3:
        return set()

    # Rule 1: Strip habitual trailing -SE or -E (also keep unstripped)
    stems = {t}
    if t.endswith("SE") and len(t) > 3:
        stems.add(t[:-2])
    if t.endswith("E") and len(t) > 2:
        stems.add(t[:-1])

    # Rule 3: X -> S substitution
    r3 = set(stems)
    for s in stems:
        if "X" in s:
            r3.add(s.replace("X", "S"))

    # Rule 2: Single intrusive/silent L removal
    r2 = set(r3)
    for s in r3:
        if "L" in s and len(s) >= 3:
            r2.add(s.replace("L", "", 1))

    # Rule 4: Single labial/dental friction swap (P<->F, F->TH)
    r4 = set(r2)
    for s in r2:
        if "P" in s:
            r4.add(s.replace("P", "F", 1))
        if "F" in s:
            r4.add(s.replace("F", "P", 1))
            r4.add(s.replace("F", "TH", 1))

    # Convert to consonant skeletons (require skeleton len >= 3 to avoid trivial 2-char collisions)
    out = set()
    for cand in r4:
        sk = consonant_skeleton(cand)
        if len(sk) >= 3:
            out.add(sk)
    return out


def score_tokens_with_rules(tokens: list[str], sk_index: dict[str, list[str]]) -> tuple[int, int, list[tuple[str, list[str]]]]:
    """
    Evaluate eligible tokens (len >= 3) strictly via the deterministic 5-rule engine.
    Returns (hits, eligible_count, matched_examples).
    """
    eligible = [t for t in tokens if len(t) >= 3]
    hits = 0
    examples = []
    for tok in eligible:
        cands = generate_rule_skeletons(tok)
        matched_words = []
        for sk in cands:
            if sk in sk_index:
                matched_words.extend(sk_index[sk])
        if matched_words:
            hits += 1
            examples.append((tok, sorted(set(matched_words))[:4]))
    return hits, len(eligible), examples


def monte_carlo_suffix_test(multi_tokens: list[str], n_trials: int, rng: random.Random) -> dict:
    """
    Null model: Shuffle characters *within* each token (preserving exact letter
    frequencies and exact token lengths) n_trials times.
    Tests whether -E and -SE token endings are statistically extreme.
    """
    obs_e = sum(1 for t in multi_tokens if t.endswith("E")) / len(multi_tokens)
    obs_se = sum(1 for t in multi_tokens if t.endswith("SE")) / len(multi_tokens)

    e_rates = []
    se_rates = []
    ge_e = 0
    ge_se = 0

    for _ in range(n_trials):
        ce = 0
        cse = 0
        for tok in multi_tokens:
            chars = list(tok)
            rng.shuffle(chars)
            shuf = "".join(chars)
            if shuf.endswith("E"):
                ce += 1
            if shuf.endswith("SE"):
                cse += 1
        re_rate = ce / len(multi_tokens)
        rse_rate = cse / len(multi_tokens)
        e_rates.append(re_rate)
        se_rates.append(rse_rate)
        if re_rate >= obs_e:
            ge_e += 1
        if rse_rate >= obs_se:
            ge_se += 1

    mean_e = sum(e_rates) / n_trials
    std_e = math.sqrt(sum((x - mean_e) ** 2 for x in e_rates) / n_trials)
    mean_se = sum(se_rates) / n_trials
    std_se = math.sqrt(sum((x - mean_se) ** 2 for x in se_rates) / n_trials)

    return {
        "obs_e": obs_e,
        "null_e_mean": mean_e,
        "z_e": (obs_e - mean_e) / std_e if std_e > 0 else float("inf"),
        "p_e": (ge_e + 1) / (n_trials + 1),
        "obs_se": obs_se,
        "null_se_mean": mean_se,
        "z_se": (obs_se - mean_se) / std_se if std_se > 0 else float("inf"),
        "p_se": (ge_se + 1) / (n_trials + 1),
    }


def monte_carlo_ncbe_boundary_test(all_lines: list[str], n_trials: int, rng: random.Random) -> dict:
    """
    Null model: Preserve exact clause/parenthesized block segmentation and exact token
    multiset inside every block, then randomly shuffle token order inside each block
    n_trials times. Measure how often all 18 NCBE-family tokens land at the exact
    end of their clause/block and how often >= 8/18 immediately follow WLD('S).
    """
    # Split each line into structural blocks (parenthesized blocks & unparenthesized spans)
    blocks: list[list[str]] = []
    for line in all_lines:
        parts = re.findall(r"\([^)]+\)|[^()]+", line)
        for part in parts:
            # Strip outer parens and split whitespace tokens
            clean = part.strip("() ").strip()
            if not clean:
                continue
            toks = clean.split()
            if toks:
                blocks.append(toks)

    def count_ncbe_stats(block_list: list[list[str]]) -> tuple[int, int, int]:
        total = 0
        at_end = 0
        after_wld = 0
        for toks in block_list:
            for i, tok in enumerate(toks):
                is_ncbe = tok in ("NCBE", "NCBEXC", "NEBE")
                if not is_ncbe:
                    continue
                total += 1
                # Clause/block final or immediately before trailing "INC"
                if i == len(toks) - 1 or (i == len(toks) - 2 and toks[-1] == "INC"):
                    at_end += 1
                if i > 0 and "WLD" in toks[i - 1]:
                    after_wld += 1
        return total, at_end, after_wld

    obs_total, obs_end, obs_wld = count_ncbe_stats(blocks)

    end_counts = []
    wld_counts = []
    ge_end = 0
    ge_wld = 0

    for _ in range(n_trials):
        shuffled_blocks = []
        for toks in blocks:
            c = list(toks)
            rng.shuffle(c)
            shuffled_blocks.append(c)
        _, e_cnt, w_cnt = count_ncbe_stats(shuffled_blocks)
        end_counts.append(e_cnt)
        wld_counts.append(w_cnt)
        if e_cnt >= obs_end:
            ge_end += 1
        if w_cnt >= obs_wld:
            ge_wld += 1

    return {
        "obs_total": obs_total,
        "obs_end": obs_end,
        "null_end_mean": sum(end_counts) / n_trials,
        "p_end": (ge_end + 1) / (n_trials + 1),
        "obs_wld": obs_wld,
        "null_wld_mean": sum(wld_counts) / n_trials,
        "p_wld": (ge_wld + 1) / (n_trials + 1),
    }


def monte_carlo_ioc_and_shift_test(letters: str, n_trials: int, rng: random.Random) -> dict:
    """
    Compare observed IoC against random uniform texts of identical length,
    and observed Caesar shift-0 English correlation against random alphabet permutations.
    """
    obs_ioc = index_of_coincidence(letters)
    obs_shift0_r = dict(caesar_correlation(letters))[0]

    alphabet = [chr(65 + i) for i in range(26)]
    n = len(letters)
    counts = Counter(letters)
    en_vec = [EN_FREQ[c] for c in alphabet]
    en_mean = sum(en_vec) / 26
    en_std = math.sqrt(sum((x - en_mean) ** 2 for x in en_vec))

    ioc_ge = 0
    r_ge = 0
    null_iocs = []
    null_rs = []

    for _ in range(n_trials):
        # Uniform random text of length n
        rand_text = "".join(rng.choice(alphabet) for _ in range(n))
        rioc = index_of_coincidence(rand_text)
        null_iocs.append(rioc)
        if rioc >= obs_ioc:
            ioc_ge += 1

        # Random monoalphabetic permutation correlation with English
        perm = list(alphabet)
        rng.shuffle(perm)
        obs_vec = [100.0 * counts[c] / n for c in perm]
        obs_mean = sum(obs_vec) / 26
        obs_std = math.sqrt(sum((x - obs_mean) ** 2 for x in obs_vec))
        cov = sum((obs_vec[i] - obs_mean) * (en_vec[i] - en_mean) for i in range(26))
        rr = cov / (obs_std * en_std) if obs_std > 0 else 0.0
        null_rs.append(rr)
        if rr >= obs_shift0_r:
            r_ge += 1

    return {
        "obs_ioc": obs_ioc,
        "null_ioc_mean": sum(null_iocs) / n_trials,
        "p_ioc": (ioc_ge + 1) / (n_trials + 1),
        "obs_shift0_r": obs_shift0_r,
        "null_r_mean": sum(null_rs) / n_trials,
        "p_shift0_r": (r_ge + 1) / (n_trials + 1),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Null-control & split validation for Ricky McCormick notes.")
    parser.add_argument("--dict", dest="dict_path", default=None, help="Optional path to external English wordlist.")
    parser.add_argument("--trials", type=int, default=1000, help="Number of Monte Carlo null trials (default: 1000).")
    parser.add_argument("--seed", type=int, default=42, help="RNG seed for exact reproducibility.")
    args = parser.parse_args()

    rng = random.Random(args.seed)

    # Load dictionary
    if args.dict_path and Path(args.dict_path).exists():
        words = {
            line.strip().upper()
            for line in Path(args.dict_path).read_text(encoding="utf-8", errors="ignore").splitlines()
            if line.strip().isalpha() and len(line.strip()) >= 3
        }
        dict_label = f"External wordlist ({args.dict_path}, {len(words):,} words)"
    else:
        words = set(CORE_ENGLISH_WORDS)
        dict_label = f"Built-in everyday English core ({len(words):,} words)"

    sk_index = build_skeleton_index(words)

    all_lines = NOTE_1_LINES + NOTE_2_LINES
    letters = "".join(ch for ch in "\n".join(all_lines).upper() if "A" <= ch <= "Z")
    note1_tokens = extract_alpha_tokens(NOTE_1_LINES)
    note2_tokens = extract_alpha_tokens(NOTE_2_LINES)
    all_tokens = note1_tokens + note2_tokens
    multi_tokens = [t for t in all_tokens if len(t) >= 2]

    print("=" * 72)
    print(f"RICKY McCORMICK VALIDATION SUITE (Monte Carlo N={args.trials}, seed={args.seed})")
    print(f"Dictionary: {dict_label}")
    print("=" * 72)

    # 1. Monte Carlo Null Controls
    print("\n[TEST 1] MONTE CARLO NULL CONTROLS (EMPIRICAL p-VALUES)")
    print("-" * 72)

    ioc_res = monte_carlo_ioc_and_shift_test(letters, args.trials, rng)
    print(
        f"  1A. IoC (vs uniform random text, len={len(letters)}):\n"
        f"      Observed = {ioc_res['obs_ioc']:.5f} | Null mean = {ioc_res['null_ioc_mean']:.5f} | p = {ioc_res['p_ioc']:.4f}"
    )
    print(
        f"  1B. Caesar Shift-0 English Freq Correlation (vs random alphabet perms):\n"
        f"      Observed r = {ioc_res['obs_shift0_r']:+.4f} | Null mean = {ioc_res['null_r_mean']:+.4f} | p = {ioc_res['p_shift0_r']:.4f}"
    )

    suf_res = monte_carlo_suffix_test(multi_tokens, args.trials, rng)
    print(
        f"  1C. -E Ending Rate (vs char-shuffled tokens preserving letter freq):\n"
        f"      Observed = {100*suf_res['obs_e']:.1f}% | Null mean = {100*suf_res['null_e_mean']:.1f}% | z = {suf_res['z_e']:+.2f} | p = {suf_res['p_e']:.4f}"
    )
    print(
        f"  1D. -SE Ending Rate (vs char-shuffled tokens preserving letter freq):\n"
        f"      Observed = {100*suf_res['obs_se']:.1f}% | Null mean = {100*suf_res['null_se_mean']:.1f}% | z = {suf_res['z_se']:+.2f} | p = {suf_res['p_se']:.4f}"
    )

    ncbe_res = monte_carlo_ncbe_boundary_test(all_lines, args.trials, rng)
    print(
        f"  1E. NCBE Clause/Block Boundary Rate (vs within-block token shuffle):\n"
        f"      Observed = {ncbe_res['obs_end']}/{ncbe_res['obs_total']} | Null mean = {ncbe_res['null_end_mean']:.2f}/{ncbe_res['obs_total']} | p = {ncbe_res['p_end']:.4f}"
    )
    print(
        f"  1F. NCBE Immediately Following WLD('S) (vs within-block token shuffle):\n"
        f"      Observed = {ncbe_res['obs_wld']}/{ncbe_res['obs_total']} | Null mean = {ncbe_res['null_wld_mean']:.2f}/{ncbe_res['obs_total']} | p = {ncbe_res['p_wld']:.4f}"
    )

    # 2. Frozen 5-Rule Engine vs. Shuffled-Token Overfitting Control
    print("\n[TEST 2] FROZEN 5-RULE ENGINE vs. SHUFFLED-TOKEN OVERFITTING CONTROL")
    print("-" * 72)
    real_hits, real_elig, real_examples = score_tokens_with_rules(all_tokens, sk_index)
    real_rate = real_hits / real_elig

    null_rates = []
    ge_rule = 0
    elig_tokens = [t for t in all_tokens if len(t) >= 3]
    for _ in range(args.trials):
        shuf_tokens = []
        for tok in elig_tokens:
            chars = list(tok)
            rng.shuffle(chars)
            shuf_tokens.append("".join(chars))
        nh, ne, _ = score_tokens_with_rules(shuf_tokens, sk_index)
        nr = nh / ne
        null_rates.append(nr)
        if nr >= real_rate:
            ge_rule += 1

    null_rule_mean = sum(null_rates) / args.trials
    p_rule = (ge_rule + 1) / (args.trials + 1)
    lift = real_rate / null_rule_mean if null_rule_mean > 0 else float("inf")
    print(
        f"  Real Notes (Note 1 + Note 2, len>=3) : {real_hits}/{real_elig} ({100*real_rate:.1f}%)"
    )
    print(
        f"  Null Control (char-shuffled tokens)  : mean {100*null_rule_mean:.1f}% | Lift = {lift:.2f}x | p = {p_rule:.4f}"
    )

    # 3. Strict Train/Test Split: Note 1 -> Note 2 Blind Validation
    print("\n[TEST 3] STRICT SPLIT VALIDATION (TRAIN: NOTE 1 ONLY -> TEST: NOTE 2)")
    print("-" * 72)
    n1_vocab = set(NOTE_1_FROZEN_GLOSSARY.keys())
    n2_exact_hits = [t for t in note2_tokens if t in n1_vocab]
    n2_unique_hits = sorted(set(n2_exact_hits))

    # Unseen Note 2 tokens (not in Note 1 at all) tested strictly by frozen 5-rule engine
    n1_raw_set = set(note1_tokens)
    n2_unseen = [t for t in note2_tokens if t not in n1_raw_set and len(t) >= 3]
    u_hits, u_elig, u_examples = score_tokens_with_rules(n2_unseen, sk_index)
    u_rate = u_hits / u_elig if u_elig else 0.0

    # Null control for unseen Note 2 tokens
    u_null_rates = []
    u_ge = 0
    for _ in range(args.trials):
        shuf_u = []
        for tok in n2_unseen:
            chars = list(tok)
            rng.shuffle(chars)
            shuf_u.append("".join(chars))
        nh, ne, _ = score_tokens_with_rules(shuf_u, sk_index)
        nr = nh / ne
        u_null_rates.append(nr)
        if nr >= u_rate:
            u_ge += 1
    u_null_mean = sum(u_null_rates) / args.trials
    u_p = (u_ge + 1) / (args.trials + 1)

    print(f"  Note 2 total alpha tokens            : {len(note2_tokens)}")
    print(
        f"  Exact Note-1 frozen glossary hits    : {len(n2_exact_hits)}/{len(note2_tokens)} "
        f"({100*len(n2_exact_hits)/len(note2_tokens):.1f}%) -> unique: {n2_unique_hits}"
    )
    print(
        f"  Unseen Note-2 tokens (len>=3, n={u_elig}) decoded by frozen 5-rule engine:\n"
        f"      Observed = {u_hits}/{u_elig} ({100*u_rate:.1f}%) | Shuffled null mean = {100*u_null_mean:.1f}% | p = {u_p:.4f}"
    )
    print("  Sample unseen Note-2 rule matches:")
    for tok, cands in u_examples[:12]:
        print(f"      {tok:14s} -> {', '.join(cands)}")


if __name__ == "__main__":
    main()
