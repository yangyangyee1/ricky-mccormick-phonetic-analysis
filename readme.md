# Ricky McCormick's Notes (1999): A Non-Cryptological Spoken-English Phonetic Shorthand Hypothesis

> **Status:** Working hypothesis (unverified by the FBI). This repository does **not** claim an official solution. It documents reproducible statistical tests and a 5-rule spoken-English phonetic shorthand model for the two notes publicly released by the FBI CRRU in 2011, along with explicit limitations and falsification criteria.

## Background

On June 30, 1999, 41-year-old Ricky McCormick was found dead in a cornfield in St. Charles County, Missouri, roughly 15–20 miles from his neighborhood near 1400 Chouteau Ave in St. Louis. Two handwritten pages of uppercase letters, numbers, dashes, and parentheses were recovered from his pockets. After 12 years of unsuccessful cryptanalysis by the FBI's Cryptanalysis and Racketeering Records Unit (CRRU) and the American Cryptogram Association (ACA), the FBI released the notes to the public in March 2011 ([Wikipedia](https://en.wikipedia.org/wiki/Ricky_McCormick%27s_encrypted_notes), [FBI Vault](https://vault.fbi.gov/ricky-mccormick/ricky-mccormick-part-01-final)).

Documented 1999 case facts:
- McCormick was a high school dropout with severe functional illiteracy (family stated he could barely write his own name).
- He did **not** own a car or hold a driver's license.
- He suffered from chronic heart and lung conditions and visited two St. Louis emergency rooms between June 22 and June 25, 1999 for chest pain and shortness of breath.
- He worked at an Amoco station on Chouteau Ave, and his girlfriend told police he had been making trips to smuggle marijuana from Orlando, Florida.

As former CRRU chief Dan Olson remarked in 2011, *"Standard routes of cryptanalysis seem to have hit brick walls... The answer is going to come from a non-cryptological source."*

## 1. Reproducible Statistical & Structural Findings

Run `python3 analyze.py` (Python 3 standard library only) to reproduce all metrics below on the standard public transcription (757 alphabetic characters, 193 alphabetic tokens, 167 tokens of length $\ge 2$):

| Metric | Observed Value | Interpretation |
| :--- | :---: | :--- |
| Overall Index of Coincidence (IoC) | **0.08869** | Higher than standard English (~0.0667); inconsistent with polyalphabetic encryption |
| Periodic IoC (periods 1–10) | **0.0870 – 0.0896** | Flat across all periods (no Vigenère/periodic key length) |
| Top Caesar Shift (Pearson $r$ vs. English) | **Shift 0 ($r = +0.6386$)** | Plaintext letter values outperform every rotation (next highest: Shift 11 at $+0.3862$) |
| Tokens ending in `-E` (len $\ge 2$) | **107 / 167 (64.1%)** | Systematic habitual suffixing rather than random cipher output |
| Tokens ending in `-SE` (len $\ge 2$) | **60 / 167 (35.9%)** | Strong rhythmic `-SE` closure pattern across both notes |
| `NCBE` family (`NCBE`/`NCBEXC`/`NEBE`) | **18 / 18 (100.0%)** | Every occurrence sits at a clause or parenthesized-block boundary; **8/18 (44.4%)** immediately follow `WLD('S)` |
| `WLD` occurrences | **13 total (1 plural `'S`)** | Only `194 WLD'S` takes plural `'S`, matching Note 2's `[NUMBER + NOUN]` slot (`6 TUNSE`, `26 MLSE`, `1/2 MUNDDLSE`) |

*Note: Minor transcription variants in the public literature (e.g., `MKNE`/`MUNE`, `ACSM`/`AESM`, `ER+E`/`ERTE`) shift IoC slightly (~0.0883–0.0887) without altering any structural conclusion.*

## 2. The Five Spoken-English Phonetic Rules

Rather than assuming a formal cipher or technical medical jargon beyond McCormick's literacy level, this model applies five consistent spoken-English shorthand habits:

1. **Habitual `-SE` / `-E` suffixing:** `PRSE` (price), `SOLE` (sold), `MRDE` (made), `VLSE` (vials).
2. **Intrusive / silent `L` (dark-L vocalization & *"would"* analogy):** `WLD` (weed), `FLRSE` (first), `TRFXL` (traffic), `CLTRSE` (quarter).
3. **`X` $\to$ `S` substitution (*"ex-sell"* $\to$ *"sell"*):** `XL` (sell), `TFXLF`/`TCXLF` (tough/to sell off), `XLRCMSP` (sell receive must pay), `MEXL` (me sell), `AU XL` (all sell), `XLYPPIY` (slippy/sloppy), `XDRLX` $\to$ `SDRLS` (stress / St. Charles / steroids / St. Louis).
4. **Labial & dental friction swaps (`P` $\leftrightarrow$ `F`, `TH` $\to$ `F`/`S`):** `PRPPIT` (profit — directly paired with Note 1 Line 8 `NOPFSE` = no profit), `FRTSE` (throat), `WSE` (with).
5. **Casual `T`-deletion & unspaced phrases:** `MSP` (must pay), `NCBE` (in cab), unlocking Note 1 Line 9 `NCBRTSE` (**in cab rates**).

## 3. Proposed Reconstructions

### Note 1 (Trade & Taxi Ledger)

| Line | Public Transcription | Proposed Reading |
| :---: | :--- | :--- |
| 1–2 | `P1` / `(MND MKNE M RSE-N-S-M-KNARE) (ACSM)` *(variant: `MNDMUNEMRSE-N-STA-UNARE` / `AESM`)* | Page 1 / Monday money/morning more, in station near (Awesome) |
| 3 | `TFRNE NPINSE NPBSE RCB RNSE NPRSE INC` | Tough run; no pay in, no pay balance, receive runs, no price, in cab |
| 4 | `PRSE N MRSE OPRE HLD WLD NCBE (TFXLF TCXLF NCBE)` | Price and more, open/operate, hold weed in cab (tough/to sell off in cab) |
| 5 | `AL-PR PPI T XLY PPIY NCBE` | All profit sloppy/slippy in cab |
| 6 | `MGKSE WLD RCB RNSE PRSE WLD RCB RNSE NT SSNE` | Makes weed, receive runs, price weed, receive runs, not soon/seen |
| 7 | `NTKSE-CRSLE-CITRSE WLD NCBE AL WLD NCBE TSME LRSE RLSE U R GLSNE AS N WLD NCBE` | *(partially unresolved)* ... quarters weed in cab, all weed in cab, this me lose/release ... in weed in cab |
| 8 | `(NOPFSE NLSRE NCBE) NTE G D DMN SENCURE RCBRNE` | (No profit, no loss in cab) not / goddamn secure recovery |
| 9 | `(TENE TFRNE NCBRTSE NCBE INC)` | (Ten, tough run, **in cab rates**, in cab) |
| 10–12 | `(FLRSE PRSE ON DE 71 NCBE)` / `(CDNSE PRSE ON SFE 74 NCBE)` / `(PR+SE PRSE ON REDE 75 NCBE)` | First / second / part price on ... 71 / 74 / 75 in cab *(exact units unresolved)* |
| 13 | `(TF NRCMSP SOLE MRDE LUSE TOTE WLD N WLD NCBE)` | Tough, and received must pay; sold, made, lose, total weed and weed in cab |
| 14 | `(194 WLD'S NCBE) (TRFXL)` | 194 weeds in cab (traffic sell) |

### Note 2 (June 22–25 ER Visits & Orlando Runs)

| Line | Public Transcription | Proposed Reading |
| :---: | :--- | :--- |
| 1 | `ALPNTE GLSE - SE ER+E` | Alupent (bronchodilator), Gelusil (antacid/chest) — ER |
| 2 | `VLSE MTSE-CTSE-WSE-FRTSE` | Vials empty — chest with throat |
| 3–4 | `PNRTRSE ONDRSE WLD NCBE` / `N WLD XLRCMSP NE WLD S TS MEXL` | Partner orders weed in cab / and weed sell receive must pay, any weed is this me sell |
| 5 | `DULMT 6 TUNSE NCBEXC` | Do limit / due amount, 6 tons/times, in cab extra/sell |
| 6–11 | `(MUNSARSTEN MU NARSE)` ... `26 MLSE 74 SPRKSE ... 175 RTRSE 35 SLE CLGSE ...` | *(mixed tallies/mileage/symptoms — largely unresolved; `NMN` = no money, `WS` = was)* |
| 12 | `651 MTCSE HTLSE NCUTC TRS NMRE` | 651 ... no cut, trips/trees no more |
| 13 | `99.84.52 UNEPLSENCRSEAOLTSENSKSENRSE` | `99.8` (temp?) + `-SE` split: `UNEPLSE / NCRSE / AOLTSE / NSKSE / NRSE` $\to$ one pulse increase a lot, in shock (or mask), nurse |
| 14 | `NSREONSE PUTSEWLD NCBE (3 XORL)` | ... put weed in cab (3 $\times$ Orlando) |
| 15–16 | `DNMSE NRSE ... NTSRCRSNE` / `LSPNSE N GSPSE MKSE RBSE NEBE AU XL 'R HM CRE N MRE NCBE` | ... not sure crossing / less pains and gasps ... in cab, all sell or him care and more in cab |
| 17 | `1/2 MUNDDLSE D-W-M-4 HPL XDRLX` | 1/2 month (or Monday) dollars, `D-W-M-4`, hospital — stress / steroids / St. Charles *(ambiguous)* |

## 4. Comparison with Prior Public Theories

- **Cryptology background (Klaus Schmeh / Cipherbrain):** The broad premise that McCormick's notes may be personal shorthand/abbreviations rather than a formal cipher has been discussed since 2011 ([Cipherbrain](https://scienceblogs.de/klausis-krypto-kolumne/2018/05/01/the-top-50-unsolved-encrypted-messages-10-ricky-mccormicks-encrypted-notes/)). However, no complete phonetic rule set was previously demonstrated across both pages.
- **Medical discharge theory (`r/codes`, 2023):** Independently noted medical terms at the top of Note 2 (`ALPNTE`, `GLSE`, `ER`, `VLSE`), but attempted to read both pages as formal clinical/insurance abbreviations (`NCBE` = "Not Covered By E-Insurance") — a vocabulary level inconsistent with McCormick's documented illiteracy.
- **Comics / Chouteau double-cipher theory (`r/coldcases`):** Assumes multi-layered indexing and high-literacy encoding, which conflicts with the plaintext shift-0 frequency profile and family accounts.

## 5. Limitations, Retrofitting Risk & Falsification Criteria

Any phonetic shorthand model with multiple sound-swap rules carries a real risk of **retrofitting** (confirmation bias against known 1999 case facts). To keep this work honest:

- **Unresolved regions:** Exact physical units for `71`, `74`, `75`, `194`, `26`, `175`, `651`, the code `D-W-M-4`, `XDRLX`, and middle clusters of Note 2 (Lines 6–11, 15) remain open.
- **Falsification test:** The only decisive way to confirm or falsify these five rules is to test them against **unreleased writing samples** from Ricky McCormick (if any exist in FBI/police files or family records). If those samples do not exhibit `-SE/-E` suffixing, `X` $\to$ `S`, intrusive `L`, or `NCBE` clause endings, this hypothesis should be rejected.

## 한국어 요약 (Korean Summary)

1999년 미국 미주리에서 발견된 **리키 맥코믹(Ricky McCormick) 암호 메모** 2장을 통계적으로 분석한 결과, 수학적 치환암호가 아니라 기능적 문맹자의 **구어체 발음 속기(Phonetic Shorthand)**일 가능성이 높다는 가설과 검증 스크립트(`analyze.py`)를 정리한 저장소입니다.

- **핵심 통계:** 일치지수(IoC) `0.08869`, 카이사르 이동값 `0`(원문 철자) 최고 상관(`r = +0.6386`), 단어 64.1%가 `-E` / 35.9%가 `-SE` 종결, `NCBE` 계열 18/18(100%) 절말·괄호말 고정.
- **5대 발음 규칙:** ① `-SE/-E` 리듬 종결, ② 묵음/삽입 `L`(`WLD`=weed), ③ `X→S`(`XL`=sell), ④ `P↔F`·`TH→F/S`(`PRPPIT`=profit, `FRTSE`=throat), ⑤ `T` 탈락 연음(`MSP`=must pay, `NCBE`=in cab).
- **한계 명시:** 사후 합리화(Retrofitting) 위험을 배제하기 위해 미확정 구간(숫자 단위, Note 2 중반부, `XDRLX`)을 투명하게 남겨두었으며, 최종 검증은 FBI/유족이 보유한 미공개 필적 대조군에 동일 규칙을 적용해야 가능합니다.

*Credits: Analysis and statistical scripting assisted by Neon (AI collaborator).*
