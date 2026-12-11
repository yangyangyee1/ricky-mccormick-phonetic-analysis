#!/usr/bin/env python3
"""
Statistical and structural verification script for Ricky McCormick's encrypted notes (1999).

Uses the widely cited public transcription (Puzzling Stack Exchange / German Wikipedia / FBI 2011 release)
with zero external dependencies (Python 3 standard library only).

Run:
    python3 analyze.py
"""

from collections import Counter
import math
import re

# Standard public transcription of Note 1 (14 lines) and Note 2 (17 lines)
NOTE_1_LINES = [
    "P1",
    "(MND MKNE M RSE-N-S-M-KNARE) (ACSM)",
    "TFRNE NPINSE NPBSE RCB RNSE NPRSE INC",
    "PRSE N MRSE OPRE HLD WLD NCBE (TFXLF TCXLF NCBE)",
    "AL-PR PPI T XLY PPIY NCBE",
    "MGKSE WLD RCB RNSE PRSE WLD RCB RNSE NT SSNE",
    "NTKSE-CRSLE-CITRSE WLD NCBE AL WLD NCBE TSME LRSE RLSE U R GLSNE AS N WLD NCBE",
    "(NOPFSE NLSRE NCBE) NTE G D DMN SENCURE RCBRNE",
    "(TENE TFRNE NCBRTSE NCBE INC)",
    "(FLRSE PRSE ON DE 71 NCBE)",
    "(CDNSE PRSE ON SFE 74 NCBE)",
    "(PR+SE PRSE ON REDE 75 NCBE)",
    "(TF NRCMSP SOLE MRDE LUSE TOTE WLD N WLD NCBE)",
    "(194 WLD'S NCBE) (TRFXL)",
]

NOTE_2_LINES = [
    "ALPNTE GLSE - SE ER+E",
    "VLSE MTSE-CTSE-WSE-FRTSE",
    "PNRTRSE ONDRSE WLD NCBE",
    "N WLD XLRCMSP NE WLD S TS MEXL",
    "DULMT 6 TUNSE NCBEXC",
    "(MUNSARSTEN MU NARSE)",
    "KLSE-LRSTE-TRSE-TRSE-MKSEN-MRSE",
    "(SAEG NSE SE N MRSE)",
    "NMNRCBRNSEP+E 2PTEWSRCBKNSE",
    "26 MLSE 74 SPRKSE 29KCNOS OLE 175 RTRSE",
    "35 SLE CLGSE UUNUTKEDKRSE PSESHLE",
    "651 MTCSE HTLSE NCUTC TRS NMRE",
    "99.84.52 UNEPLSENCRSEAOLTSENSKSENRSE",
    "NSREONSE PUTSEWLD NCBE (3 XORL)",
    "DNMSE NRSE 1N2 NTRLERC BRNSE NTSRCRSNE",
    "LSPNSE N GSPSE MKSE RBSE NEBE AU XL 'R HM CRE N MRE NCBE",
    "1/2 MUNDDLSE D-W-M-4 HPL XDRLX",
]

# Standard English letter frequencies (%) for Caesar shift correlation check
EN_FREQ = {
    "A": 8.167, "B": 1.492, "C": 2.782, "D": 4.253, "E": 12.702,
    "F": 2.228, "G": 2.015, "H": 6.094, "I": 6.966, "J": 0.153,
    "K": 0.772, "L": 4.025, "M": 2.406, "N": 6.749, "O": 7.507,
    "P": 1.929, "Q": 0.095, "R": 5.987, "S": 6.327, "T": 9.056,
    "U": 2.758, "V": 0.978, "W": 2.360, "X": 0.150, "Y": 1.974,
    "Z": 0.074,
}


def index_of_coincidence(letters: str) -> float:
    n = len(letters)
    if n < 2:
        return 0.0
    counts = Counter(letters)
    return sum(c * (c - 1) for c in counts.values()) / (n * (n - 1))


def periodic_ioc(letters: str, max_period: int = 10) -> dict[int, float]:
    result = {}
    for p in range(1, max_period + 1):
        slices = [letters[i::p] for i in range(p)]
        result[p] = sum(index_of_coincidence(s) for s in slices) / p
    return result


def caesar_correlation(letters: str) -> list[tuple[int, float]]:
    """Compute Pearson correlation between shifted letter frequencies and standard English."""
    n = len(letters)
    counts = Counter(letters)
    en_vec = [EN_FREQ[chr(65 + i)] for i in range(26)]
    en_mean = sum(en_vec) / 26
    en_std = math.sqrt(sum((x - en_mean) ** 2 for x in en_vec))

    scores = []
    for shift in range(26):
        obs_vec = [100.0 * counts[chr(65 + (i + shift) % 26)] / n for i in range(26)]
        obs_mean = sum(obs_vec) / 26
        obs_std = math.sqrt(sum((x - obs_mean) ** 2 for x in obs_vec))
        cov = sum((obs_vec[i] - obs_mean) * (en_vec[i] - en_mean) for i in range(26))
        r = cov / (obs_std * en_std) if obs_std > 0 else 0.0
        scores.append((shift, r))
    return sorted(scores, key=lambda x: x[1], reverse=True)


def extract_alpha_tokens(lines: list[str]) -> list[str]:
    tokens = []
    for line in lines:
        for tok in re.findall(r"[A-Za-z]+", line):
            tokens.append(tok.upper())
    return tokens


def analyze_ncbe_positions(lines: list[str]) -> tuple[int, int, int]:
    """
    Inspect every occurrence of the NCBE family (NCBE, NCBEXC, NCBRTSE, NEBE).
    Returns: (total_ncbe_exact, clause_or_block_final, preceded_by_wld)
    """
    total = 0
    end_pos = 0
    after_wld = 0

    for line in lines:
        # Match NCBE / NCBEXC / NEBE (excluding NCBRTSE which is an internal compound)
        for m in re.finditer(r"\b(NCBE(?:XC)?|NEBE)\b", line):
            total += 1
            after = line[m.end():].strip()
            before = line[:m.start()].strip()
            # End of line, end of parenthesized block, or immediately before next clause/block
            if (
                after == ""
                or after.startswith(")")
                or after.startswith("(")
                or after.startswith("INC)")
                or after.startswith("AL ")
                or after.startswith("TSME")
                or after.startswith("AU ")
            ):
                end_pos += 1
            if re.search(r"WLD(?:'S)?$", before):
                after_wld += 1

    return total, end_pos, after_wld


def analyze_wld_occurrences(lines: list[str]) -> list[tuple[int, str, str]]:
    """Return all occurrences of WLD with their immediate surrounding context."""
    hits = []
    for idx, line in enumerate(lines, 1):
        for m in re.finditer(r"\S*WLD\S*", line):
            hits.append((idx, m.group(0), line))
    return hits


def main() -> None:
    all_lines = NOTE_1_LINES + NOTE_2_LINES
    all_text = "\n".join(all_lines)
    letters = "".join(ch for ch in all_text.upper() if "A" <= ch <= "Z")
    tokens = extract_alpha_tokens(all_lines)
    multi_tokens = [t for t in tokens if len(t) >= 2]

    print("=" * 68)
    print("RICKY McCORMICK NOTES (1999) - STATISTICAL & STRUCTURAL CHECK")
    print("=" * 68)
    print(f"Total alphabetic characters : {len(letters)}")
    print(f"Total alphabetic tokens     : {len(tokens)} (len >= 2: {len(multi_tokens)})")
    print()

    # 1. Index of Coincidence
    ioc = index_of_coincidence(letters)
    p_iocs = periodic_ioc(letters, 10)
    print(f"[1] Overall Index of Coincidence (IoC): {ioc:.5f}  (Standard English ~0.0667)")
    print("    Periodic IoC (periods 1-10):")
    print("   ", "  ".join(f"p={p}:{v:.4f}" for p, v in p_iocs.items()))
    print()

    # 2. Caesar shift correlation
    caesar = caesar_correlation(letters)
    print("[2] Top 5 Caesar Shifts by Correlation with Standard English Frequency:")
    for shift, corr in caesar[:5]:
        tag = "  <-- PLAINTEXT (shift 0)" if shift == 0 else ""
        print(f"    Shift {shift:2d}: r = {corr:+.4f}{tag}")
    print()

    # 3. Suffix regularity (-E and -SE)
    end_e = sum(1 for t in multi_tokens if t.endswith("E"))
    end_se = sum(1 for t in multi_tokens if t.endswith("SE"))
    print(f"[3] Suffix Regularity (tokens with len >= 2, n={len(multi_tokens)}):")
    print(f"    Ends in -E  : {end_e:3d}/{len(multi_tokens)} ({100.0 * end_e / len(multi_tokens):.1f}%)")
    print(f"    Ends in -SE : {end_se:3d}/{len(multi_tokens)} ({100.0 * end_se / len(multi_tokens):.1f}%)")
    print()

    # 4. NCBE positional anchoring
    ncbe_total, ncbe_end, ncbe_after_wld = analyze_ncbe_positions(all_lines)
    print("[4] NCBE Family Positional Anchoring (NCBE / NCBEXC / NEBE):")
    print(f"    Total occurrences          : {ncbe_total}")
    print(f"    Clause / block boundary    : {ncbe_end}/{ncbe_total} ({100.0 * ncbe_end / ncbe_total:.1f}%)")
    print(f"    Immediately after WLD('S)  : {ncbe_after_wld}/{ncbe_total} ({100.0 * ncbe_after_wld / ncbe_total:.1f}%)")
    print()

    # 5. WLD occurrences and plural 'S check
    wld_hits = analyze_wld_occurrences(all_lines)
    plural_wld = [tok for _, tok, _ in wld_hits if "'S" in tok]
    print(f"[5] WLD Occurrences: {len(wld_hits)} total; with plural 'S: {len(plural_wld)} ({plural_wld})")
    print()

    # 6. Top character frequencies
    top_chars = Counter(letters).most_common(10)
    print("[6] Top 10 Letter Frequencies:")
    print("   ", "  ".join(f"{ch}:{cnt}({100.0 * cnt / len(letters):.1f}%)" for ch, cnt in top_chars))


if __name__ == "__main__":
    main()
