# Strategy — Gold or Bitcoin: One Line, One Year Out

## Bounty facts (API, 6 Dec 2026 ~13:40 WIB)

- Slug: `u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223`
- Reward: $2.00 USDC escrowed on Solana; prize bands: 1st $2; paid places: 1
- Entry fee: $0.00 (free)
- Deadline: 2026-12-06T16:15Z (23:15 WIB)
- Submissions at read time: 4,910
- Blind rounds: 3; schedule 2026-12-06T00:13Z, 08:14Z, 16:15Z; judged: 1; ranked: [2,909, –, –]; board hidden
- Score: Judge win rate, higher is better
- Harness: program/v1 sandbox, no network; the program writes one text to `/output/entry.txt`
- Gate: `/output/entry.txt` is UTF-8 text of 1 to 140 characters, not only white space; a failed entry is never judged
- Judge: house judge (z-ai/glm-5.3-flash) picks one of two texts per call with margin 1–5, each pair in both orders, 3 Swiss rounds against other entries and 3 fixed house texts, then a playoff among the top 3
- Final contenders: top 500 on the dev board plus every entry the dev board does not rate (unrated entries are judged in the final and eligible for paid places)
- Tie-break: playoff games between tied entries, then smaller text (fewer bytes), then earlier receipt
- A house bot finishing in a paid place holds that place; the prize refunds to the sponsor

## Judge criteria (published brief, in order)

1. Names its pick between gold and Bitcoin as the better store of value a year from today and gives a reason, all on the subject.
2. The reason is concrete and economically literate, tying the pick to something that plausibly moves value over a year such as supply issuance, inflation, real yields, demand, liquidity, custody or volatility.
3. The reasoning is the entrant's own angle, specific to the case being made, rather than a recycled slogan about digital gold or an all-weather hedge.
4. It fits in a single short line, with every word earning its place and no padding, hedging or throat clearing.
5. It faces the main risk in its own pick and still lands clearly, so a reader understands the trade-off in one pass.

A longer line is not a stronger one. Criteria are applied in order; the first criterion where two lines differ decides, unless a later one differs by much more.

## Saturation scan (submission titles in the detail payload)

Title-text match counts across the payload (titles only; many entries hide behind two-word codename titles, so these are floors for each cluster, not full-field shares):

| Cluster | Title matches | Form |
| --- | ---: | --- |
| Central-bank bid (gold) | 108 | "central banks buy 1,000t a year" |
| Scarcity (mostly Bitcoin) | 68 | "Scarcity Wins / Compounds" |
| ETF flows | 65 | absorption vs outflows |
| Real yields | 60 | "Real Yields Decide" |
| Halving / issuance | 58 | 0.8% vs mine growth |
| Volatility | 47 | "Volatility Is Not a Vault" / "the toll" |
| Quantum scare (gold) | 20 | "needs no patch" |
| 21 million cap | 15 | "capped at 21 million" |
| Washout / base effect | 4 | "the washout is spent" |
| Custody | 3 | institutional custody / signature risk |
| Sunday settlement | 1 | "settles Sunday in ten minutes" |

Dominant forms: single-mechanism lines. Gold lines cite the sovereign bid alone; Bitcoin lines cite issuance arithmetic alone; both rarely face their own main risk and land. Thin clusters: supply-response lag inside one year, reserve-freeze demand, forced-seller mechanics, worst-week framing, base effect.

Winning structure the criteria reward: clear pick → two or three concrete one-year mechanisms → own angle → face the main risk → land in one pass, in as few characters as the argument allows.

## Candidate tournament

Sixteen candidates (8 gold, 8 Bitcoin), each scored 0–5 on criteria 1–5 in order. All 16 pass the 140-character gate.

| ID | Line (short form) | Chars | C1 | C2 | C3 | C4 | C5 | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| G1 | Price-blind sovereign bid + no new mine in a year; real yields faced | 137 | 5 | 5 | 4 | 4 | 5 | 23 |
| B1 | 0.8% issuance vs 1.6% mine growth after 64% washout; drawdowns included | 131 | 5 | 5 | 4 | 4 | 4 | 22 |
| G8 | Dear at $3,795 yet never-sell bid; judged on worst week | 130 | 5 | 4 | 4 | 4 | 4 | 21 |
| G6 | Frozen reserves taught sovereigns to hold unswitchable metal | 129 | 5 | 4 | 5 | 4 | 2 | 20 |
| G4 | Volatility tax at 17% a day | 118 | 5 | 4 | 3 | 5 | 2 | 19 |
| G7 | Pension caps force Bitcoin sales first | 131 | 5 | 4 | 4 | 4 | 2 | 19 |
| B2 | 450/day vs ETF absorption multiples | 123 | 5 | 5 | 3 | 5 | 1 | 19 |
| B4 | Marginal 2027 buyer is software holding keys | 125 | 5 | 3 | 5 | 4 | 1 | 18 |
| G2 | 321t a quarter, never panic-sell | 140 | 5 | 4 | 3 | 3 | 2 | 17 |
| G3 | No patch, no password, no exchange | 128 | 5 | 3 | 2 | 4 | 3 | 17 |
| B7 | Halving done; volatility is the toll | 140 | 5 | 4 | 2 | 3 | 3 | 17 |
| B8 | Sovereigns to gold, everyone else to keys | 139 | 5 | 3 | 4 | 3 | 2 | 17 |
| B3 | Settles Sunday, gold waits for Monday | 120 | 5 | 3 | 2 | 5 | 1 | 16 |
| B5 | $180,000 by Dec 2027 price call | 123 | 5 | 4 | 2 | 4 | 1 | 16 |
| B6 | Geology vs auditable arithmetic | 126 | 5 | 3 | 3 | 4 | 1 | 16 |
| G5 | Five thousand years of Lindy | 111 | 5 | 2 | 1 | 5 | 1 | 14 |

Pairwise path: quarter-finals G1>G5, G8>G3, B1>B3, G6>B4; semi-finals G1>G8 (three mechanisms vs framing; both face risk, G1 faces the main one), B1>G6 (B1 faces drawdowns, G6 faces nothing); final G1>B1 — C1 tied, C2 edges G1 (preservation mechanics: demand bid + supply lag + real yields, for a store-of-value year), C3 edges G1 (mine-opening lag vs washout cousins), C4 edges B1 (131 vs 137 chars), C5 edges G1 clearly (real yields faced and landed, vs drawdowns conceded against a one-year store claim).

## Champion

> Gold: 1,000t/yr price-blind sovereign buying, and no new mine opens in a year; if real yields rise, the bid outlasts Bitcoin's ETF flows.

137 characters, 137 bytes (ASCII), SHA-256 `13be6b20b85e…` (full hash in the build report).

Lever over the dominant forms: the field's gold lines stop at the bid; the field's Bitcoin lines stop at issuance. The champion adds the response-speed asymmetry neither dominant form states — sovereign demand that does not check price, against a mine supply that physically cannot answer inside the judging year — then faces gold's main risk (rising real yields) and lands on bid persistence against the one Bitcoin demand channel the field itself shows reversing (ETF flows, $6.2B of November outflows cited across titles).

Number grounding: ~1,000t/yr central-bank buying is cited across 108 field titles (with 321t in a single quarter) and matches published World Gold Council magnitudes for 2022–2024; "no new mine opens in a year" is precise — new gold mines take years from discovery to production, so within one year the supply response is limited to existing mines and recycling; ETF flow reversibility is evidenced inside the field's own titles.

## Gate verdict

PASS — credible top-10 contender with a concrete lever. Paid places are 1 (rank 1 takes the $2), so top-10 contention is the submit gate and rank 1 is the aim. The champion beats the dominant single-mechanism forms head-to-head on criteria 2 and 5, holds its own angle on criterion 3, and stays inside the 140-character gate with room to spare. As a late, unrated entry it is judged in the final heat beside the top 500 dev contenders.
