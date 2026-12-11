# Ricky McCormick's Notes (1999): Statistical Structure, Ledger Format & Overfitting Limits

> **Status:** Structural & statistical analysis + tiered working hypotheses (NOT an official decipherment). Like the Tamam Shud (Somerton Man) code, Ricky McCormick's notes appear to be irreversible, lossy personal shorthand rather than a formal mathematical cipher. While unique plaintext recovery of long fused strings (`len ≥ 6`) is theoretically impossible without external ground truth, quantitative analysis cleanly separates **Track 1 (verified structural backbone)** from **Track 2 (high-probability lexical anchors)** and **Track 3 (high-risk speculative glosses)**.

## Background

On June 30, 1999, 41-year-old Ricky McCormick was found dead in a cornfield in St. Charles County, Missouri. Two handwritten pages of uppercase letters, numbers, dashes, and parentheses were recovered from his pockets. After 12 years of cryptanalysis by the FBI's Cryptanalysis and Racketeering Records Unit (CRRU) and the American Cryptogram Association (ACA), the FBI released the notes to the public in March 2011 ([Wikipedia](https://www.google.com/search?q=https%3A%2F%2Fen.wikipedia.org%2Fwiki%2FRicky_McCormick%2527s_encrypted_notes), [FBI Vault](https://www.google.com/search?q=https%3A%2F%2Fvault.fbi.gov%2Fricky-mccormick%2Fricky-mccormick-part-01-final)).

Documented 1999 case facts:
- McCormick was a high school dropout with severe functional illiteracy (family members stated he had long written personal "encrypted" notes only he could read).
- He did **not** own a car or hold a driver's license.
- He suffered from chronic heart and lung conditions (including asthma) and visited St. Louis emergency rooms between June 22 and June 25, 1999—days before his death—for chest pain and shortness of breath.

## Track 1: Reproducible Statistical & Structural Findings (Verified Backbone)

Run `python3 analyze.py` and `python3 benchmark.py` (Python 3 standard library only) to reproduce all metrics below on the standard public transcription (`757` alphabetic characters, `193` alpha tokens, `167` tokens of length ≥ 2).

### 1.1 Non-Cipher Statistical Proof

| Metric | Observed Value | Baseline / Control | Interpretation |
| :--- | :---: | :---: | :--- |
| Overall Index of Coincidence (IoC) | **0.08869** | 0.03847 (random) | Far above English (~0.0667); inconsistent with polyalphabetic ciphers |
| Periodic IoC (periods 1–10) | **0.0870 – 0.0896** | Flat across periods | No Vigenère / periodic key length |
| Top Caesar Shift (Pearson *r* vs. English) | **Shift 0 (*r* = +0.6386)** | 2nd: Shift 11 (+0.3862) | Unshifted plaintext consonant skeleton |
| Tokens ending in `-E` (len ≥ 2) | **107 / 167 (64.1%)** | 17.2% (*z* = +16.95) | Habitual personal suffixing |
| Tokens ending in `-SE` (len ≥ 2) | **60 / 167 (35.9%)** | 4.0% (*z* = +22.31) | Strong rhythmic `-SE` closure habit |
| 737-Word Control: Everyday English | **30.1% (*p* = 0.0020)** | Unrelated domain: **1.4%** (*p* = 0.6986) | Statistically significant English signal |
| Out-of-Sample Split (Note 1 → Note 2, *n* = 58) | **25.9% (15/58, Lift 2.12x)** | *p* = 0.0010 | Rules generalize across pages on short tokens |

### 1.2 The `len ≥ 6` Overfitting Cliff (Why Full Decipherment Fails)

Breaking down the `benchmark.py` English match rate by token length reveals why short anchors are readable while long strings trigger severe overfitting:

| Token Length | Everyday English Match Rate | Status |
| :---: | :---: | :--- |
| `len = 3` | **51.5%** | Strong English signal |
| `len = 4` | **29.8%** | Significant English signal |
| `len = 5` | **29.0%** | Significant English signal |
| **`len ≥ 6`** | **4.0% (*p* = 0.3533)** | **Signal collapses — irreversible lossy compression** |

Vowel deletion creates a many-to-one mapping (e.g., `PRSE` collides with *price / purse / press / parts*). When combined with missing word boundaries in fused `len ≥ 6` strings (`UNUTKEDKRSE`, `NTSRCRONE`, `AOLTSENSKSENRSE`), multiple plausible English readings exist simultaneously, making unique recovery impossible without external ground truth—the same fundamental barrier seen in the **Tamam Shud** code.

### 1.3 Unmistakable Ledger / Log Structure

Even without claiming certainty on individual semantics, five macro-structural features establish that the notes are a structured personal ledger/log rather than prose or a cipher:

1. **Fixed Boundary Tag (`NCBE`):** Appears **18 / 18 times (100.0%)** strictly at clause or parenthetical block endings (`8/18` immediately after `WLD('S)`).
2. **3-Tier Parallel Price/Rate Block (`1-10` to `1-12`):** Identical syntactic frame incrementing `71 → 74 → 75`: `(FLRSE PRSE ONDE 71 NCBE)` / `(CDNSE PRSE ONSDE 74 NCBE)` / `(PRTSE PRSE ONREDE 75 NCBE)`.
3. **Counted Item Pluralization (`1-14`):** `WLD` occurs 13 times, taking the plural/possessive `-S` **only once**—immediately after the final total `194 WLD'S`.
4. **Itemized Numerical Ledger (`2-10`):** Explicit `[NUMBER] [ITEM]` sequence (`36 MLSE 74 SPRKSE 29 KENOS OLE 173 RTRSE`).
5. **Conjunction & Collocation Regularity:** Spaced standalone `N` occupies `A 'n' B` conjunction slots, and `RCB RNSE` recurs 5 times as a fixed pair.

## Track 2: High-Probability Working Hypotheses (Unverified Externally)

These readings align strongly with structural slots and documented 1999 facts, but **lack external verification** and should not be treated as proven:

- **Hospital / Asthma Medication Anchors (`2-1` to `2-2`):** Matching McCormick's documented June 22–25, 1999 ER visits:
  - `2-1.` `ALPNTE GLSE - SE ER+E` → *Alupent (1990s bronchodilator), Gelusil — see ER*
  - `2-2.` `VLSE MTSE-CTSE-WSE-FRTSE` → *Vials empty — chest / cuts ...*
- **High-Anchor Short Words:** `PRSE` (*price*), `MRSE` (*more*), `NMN` (*no money*), `NMRE` (*no more*), `PUTSE` (*puts*), `MKSE` (*makes*).
- **Productive `CB` Root & `WLD`:** `CB` recurs productively across `NCBE`, `RCB`, `NCBRTSE`, `NCBEXC`. Reading `CB = cab` (*in cab*, *our cab runs*) and `WLD = weed` fits the ledger frame well, **but neither is externally confirmed**.

## High-Resolution Scan Transcription Corrections

Close inspection of the original FBI scans reveals several transcription differences from common online copies that affect downstream readings:

| Line | Common Online Transcription | High-Res Scan Reading |
| :---: | :--- | :--- |
| `1-2` | `MNDMUNEMRSE-N-STA-UNARE (AESM)` | `(MND MKNE MRSE-N-S-M-KNARE) (ACSM)` |
| `1-4` | `(TFXLF TCXLF NCBE)` | `(TFXLF TCXL NCBE)` (no trailing `F`) |
| `1-5 / 1-6` | `MEKSE WLD RCB RNSE PRSE` placed on `1-6` | Written on the right half of `1-5`; `1-6` starts with `WLD RCB RNSE NT SSNE` |
| `1-11` | `ON SFE 74` | `ONSDE 74` (`D`, not `F`) |
| `2-10` | `26 MLSE ... 175 RTRSE` | `36 MLSE 74 SPRKSE 29 KENOS OLE 173 RTRSE` |
| `2-13` | `AORTSEN` (some readings) | `AOLTSEN` (`L`, not `R`) |
| `2-14` | `(3 XORL)` | Confirmed `(3 XORL)` (`O` + `R` before `L`) |
| `2-15` | `NTSRCRSNE` | `NTSRCRONE` (small `O` 3rd from end) |

## Track 3: Speculative Full-Text Working Gloss (High Overfitting Risk)

> **Warning:** Lines marked **High Overfit Risk** contain `len ≥ 6` fused clusters or unverified colloquial splits. Treat Track 3 strictly as a discussion draft—not a verified translation.

### Note 1 (Speculative Ledger Draft)

| Line | Transcription | Speculative Working Gloss (Track 3) | Risk |
| :---: | :--- | :--- | :---: |
| `1-1` | `P1` | Page 1 | Low |
| `1-2` | `(MND MKNE MRSE-N-S-M-KNARE) (ACSM)` | (Monday, makin' more-n-some - corner) (ask 'em) | High |
| `1-3` | `TFRNE NPINSE NPBSE RCB RNSE NPRSE INC` | Different — no pay in, no pay back/balance, our cab runs, no price inc. | Medium |
| `1-4` | `PRSE N MRSE OPRE HLD WLD NCBE (TFXLF TCXL NCBE)` | Price 'n' more, over hold WLD in cab (tough sell off, to see sell in cab) | **High** |
| `1-5` | `AL-PRPPIT XLYPPIY NCBE MEKSE WLD RCB RNSE PRSE` | All proper, pay it - sell ya, pay in cab; makes WLD, our cab runs, price | **High** |
| `1-6` | `WLD RCB RNSE NT SSNE NTKSE-CRSLE-CLTRSE WLD NCBE` | WLD, our cab runs, not soon — no takes: crystal, citrus/citrate — WLD in cab | **High** |
| `1-7` | `AL WLD NCBE TSME LRSE RLSE U R GLSNE AS N WLD NCBE` | All WLD in cab, this time lose/release, you are losing as in WLD in cab | Medium |
| `1-8` | `(NOPFSE NLSRE NCBE) NTE G D DMN SENCURE RCBRNE` | (No profit, no loss in cab) Note: goddamn secure, our cab run | Medium |
| `1-9` | `(TENE TFRNE NCBRTSE NCBE INC)` | (Ten transfer, in-cab rates, in cab inc.) | Medium |
| `1-10` | `(FLRSE PRSE ONDE 71 NCBE)` | (First price on the 71 in cab) | Low-Med |
| `1-11` | `(CDNSE PRSE ONSDE 74 NCBE)` | (Second price on side 74 in cab) | Low-Med |
| `1-12` | `(PRTSE PRSE ONREDE 75 NCBE)` | (Third/parts price already 75 in cab) | Low-Med |
| `1-13` | `(TF NRCMSP SOLE MRDE LUSE TOTE WLD N WLD NCBE)` | (Tough, and our cab must pay — sold, made, lose, total WLD 'n' WLD in cab) | Medium |
| `1-14` | `(194 WLD'S NCBE) (TRFXL)` | (194 WLD's in cab) (traffic/transfer sell) | Low-Med |

### Note 2 (Speculative Hospital + Ledger Draft)

| Line | Transcription | Speculative Working Gloss (Track 3) | Risk |
| :---: | :--- | :--- | :---: |
| `2-1` | `ALPNTE GLSE - SE ER+E` | Alupent, Gelusil — see ER | Track 2 |
| `2-2` | `VLSE MTSE-CTSE-WSE-FRTSE` | Vials empty — cuts - ways - forties/freights *(or chest/throat)* | Track 2 / Med |
| `2-3` | `PNRTRSE ONDRSE WLD NCBE` | Partner orders WLD in cab | Medium |
| `2-4` | `N WLD XLRCMSP NE WLD S TS MEXL` | 'n' WLD, sell our cab must pay — any WLD's, this me sell | Medium |
| `2-5` | `DULMT 6 TUNSE NCBEXC` | Due limit 6 tens/turns, in cab extra | Medium |
| `2-6` | `(MUNSAISTEN MU NARSE)` | (Man says ten, move near) | **High** |
| `2-7` | `KLSE-LRSTE-TRSE-TRSE-MKSEN-MRSE` | Calls - last - trips - trips - makin' - more | Medium |
| `2-8` | `(SAEG NSE SE N MRSE)` | (Sayings, say 'n' more) | **High** |
| `2-9` | `NMNRCBRNSEPTE 2PTEWSRCBKNSE` | No money, our cab runs, put 2 put, was our cab coins | **High** |
| `2-10` | `36 MLSE 74 SPRKSE 29 KENOS OLE 173 RTRSE` | $36 Miles, $74 Sparks, $29 Keno's old, $173 Ritter's | Medium |
| `2-11` | `35 SLE CLGSE UNUTKEDKRSE PSESHLE` | $35 [name/sale?] \| you know, take doctors' special | **Very High** |
| `2-12` | `651 MTCSE HTLSE NCUTCTRS NMRE` | 651 matches hotels, no cut, cutters no more | **High** |
| `2-13` | `99.84.52 UNEPLSENCRSEAOLTSENSKSENRSE` | 99.8 (4:52) — you any pills? no cares, all Tussin, suction, nurse | **Very High** |
| `2-14` | `NSREONSE PUTSEWLD NCBE (3 XORL)` | Insurance \| puts WLD in cab (3x or all?) | **Very High** |
| `2-15` | `DNMSE NRSE 1N2 NTRLERC BRNSE NTSRCRONE` | Don't miss near 1 'n' 2, natural our cab runs — not sure, carry on | **Very High** |
| `2-16` | `LSPNSE N GSPSE MKSE RBSE NEBE AU XL 'R HM CRE N MRE NCBE` | Less pennies 'n' gossips makes rubs/robs in cab, all sell or him care no more in cab | **Very High** |
| `2-17` | `1/2 MUNDDLSE D-W-M-4 HPL XDRLX` | 1/2 Monday/month deals \| Day-Week-Month-4, half pill/hospital, **`[XDRLX unresolved]`** | **High** |

## Reproducing the Analysis

```bash
python3 analyze.py     # IoC, Caesar shift correlation, -E/-SE suffix z-scores, NCBE/WLD structural stats
python3 benchmark.py   # 737-word dictionary control, Note 1->Note 2 unseen split, len>=6 collapse test
```

## Falsification Criteria

The only decisive test of Track 2 and Track 3 semantics is comparing them against **unreleased writing samples** from Ricky McCormick (if any exist in law enforcement or family records). If those samples do not exhibit `-E/-SE` suffixing, consonant-skeleton compression, or `NCBE`-style clause markers, this shorthand model should be rejected.

## 한국어 요약 (Korean Summary)

1999년 미국 미주리에서 발견된 **리키 맥코믹(Ricky McCormick) 암호 메모** 2장을 통계·구조적으로 분석한 저장소입니다. 이 분석은 "원문 100% 해독 완료"를 주장하지 않으며, 결과를 3단계 신뢰도로 엄격히 분리합니다.

- **Track 1 (확정 뼈대 — 통계·구조 팩트):** 일치지수(IoC) `0.08869`, 시저 Shift 0 최고 상관(`r = +0.6386`), `-E`(`64.1%`) / `-SE`(`35.9%`, `z = +22.31`) 어미 습관, 737단어 대조군 유의미성(`30.1%`, `p = 0.0020`), `NCBE` 18/18 절말 고정, `1-10~1-12` 3단 가격표, `194 WLD'S` 유일 복수형 합계, `2-10` 숫자 장부 구조를 확인했습니다. 반면 **6글자 이상(`len ≥ 6`)에서는 매칭률이 `4.0%`(`p = 0.3533`)로 붕괴**하여, 타맘슈드 암호와 마찬가지로 외부 정답지 없는 전문 복원은 이론상 불가능합니다.
- **Track 2 (최상위 유력 가설):** 사망 며칠 전 실제 병원 방문 기록과 맞물리는 `2-1~2-2`(`ALPNTE` = 알루펜트, `VLSE MTSE` = 약병 비었음)와 단문 앵커 어휘(`PRSE, MRSE, NMN, NMRE, PUTSE`), `CB` 어근(`cab` 추정)을 제시합니다(외부 물증 미확인).
- **Track 3 (참고용 고위험 추정):** 6글자 이상 뭉친 줄(`1-4~1-5`, `2-11`, `2-13~2-16` 등)의 작업 가설을 과적합 경고와 함께 투명하게 공개하여 반박·토론을 받습니다.
