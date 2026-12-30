# Evaluation material for Telegraph, Season II Part 2

Preference pairs for the Telegraph evaluation pool. Each row has a question, a reference answer, a better answer and a worse answer, uploaded from
`0x45342914DCc8C39Bc9499ca23D329150241296aD` on Ethereum Sepolia.

The idea is simple: **the reference should still be right next month.** Rows ask about a closed period, a mined block, a published record or a finished game, not about "now".
Anyone can check a reference against the source URL stored with the row.

**Demo:** [demo.mp4](demo.mp4) (under 3 minutes, narrated) and its [transcript](demo-transcript.md). To repeat the calculation it shows: `python3 check.py 900000`.

## Inventory

State of the pool on 30 December 2026, 21:36 UTC. *Accepted* rows passed the network's material check and are the ones entered. *Held* rows wait for review and *rejected* rows failed; neither is claimed. The live state of every row is public:
`https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x45342914DCc8C39Bc9499ca23D329150241296aD&limit=5000&offset=0` (three pages of 5,000)

| Intent | Reference source | Licence or status | Uploaded | Accepted | Held | Rejected |
|---|---|---|---:|---:|---:|---:|
| `CORPORATE_REGISTRY_LOOKUP_GENERAL` | GLEIF LEI records | CC0 | 1,308 | 779 | 529 | 0 |
| `CRYPTO_TRANSFER_VERIFY_GENERAL` | public JSON-RPC nodes: Ethereum, Base, Arbitrum One, OP Mainnet, Polygon, BNB Chain | chain data | 361 | 183 | 178 | 0 |
| `CVE_LOOKUP_CVSS` | NIST NVD CVSS records with the CISA KEV catalogue | US public domain | 592 | 164 | 377 | 51 |
| `FINANCIAL_DATA_GENERAL` | SEC EDGAR XBRL frames | US public domain | 288 | 241 | 47 | 0 |
| `GAME_RESULT_GENERAL` | MLB Stats API and NHL API | factual results | 1,466 | 979 | 405 | 82 |
| `GRID_POWER_PRICE_GENERAL` | energy-charts.info day-ahead prices | source terms per zone | 192 | 109 | 63 | 20 |
| `INVOICE_LEDGER_RECONCILE_GENERAL` | computed cases, marked synthetic | own work | 871 | 641 | 229 | 1 |
| `MACRO_ECONOMIC_INDICATOR_GENERAL` | World Bank WDI, SL.UEM.TOTL.ZS | CC BY 4.0 | 753 | 471 | 127 | 155 |
| `MINING_HASHPRICE_VERIFY_GENERAL` | mempool.space block data | chain data | 592 | 544 | 48 | 0 |
| `ONCHAIN_TX_LOOKUP_GENERAL` | public JSON-RPC nodes: Ethereum, Base, Arbitrum One, OP Mainnet, Polygon, BNB Chain | chain data | 410 | 353 | 57 | 0 |
| `REGULATORY_FILING_MONITOR_GENERAL` | SEC EDGAR submissions | US public domain | 985 | 823 | 160 | 2 |
| `SANCTIONS_SCREENING_MATCH_GENERAL` | OFAC SDN list | US public domain | 1,008 | 612 | 388 | 8 |
| `SLA_COMPLIANCE_GENERAL` | computed cases, marked synthetic | own work | 355 | 322 | 31 | 2 |
| `TVL_LOOKUP_GENERAL` | DefiLlama chain TVL | public API | 518 | 120 | 398 | 0 |
| `VALIDATOR_PERFORMANCE_VERIFY_GENERAL` | Ethereum beacon API | chain data | 716 | 5 | 375 | 336 |
| `VULNERABILITY_TRIAGE_GENERAL` | NIST NVD CVSS records with the CISA KEV catalogue | US public domain | 832 | 717 | 103 | 12 |
| `WAREHOUSE_INVENTORY_GENERAL` | computed cases, marked synthetic | own work | 246 | 161 | 82 | 3 |
| `WEATHER_FORECAST_VERIFY_GENERAL` | Open-Meteo historical archive (ERA5), place names from GeoNames | CC BY 4.0 | 1,532 | 1,469 | 53 | 10 |
| Small pilots (7 intents) | mixed | mixed | 212 | 20 | 137 | 55 |
| **Total** | | | **13,237** | **8,713** | **3,787** | **737** |

## How references are made

- **Records and measurements** come straight from the source's API. No language model writes or edits a value.
- **Derived values** are computed, and the working is in the reference. Hashprice, for example, is block reward x 144 / implied hashrate, with difficulty and reward given in the question.
- **Computed business cases** (invoices, three-way matches, stock, SLAs) are fictional and marked `synthetic`. Every input is in the question, so the answer can be recalculated.
- **CVE rows** are skipped when NVD holds several v3 scores that disagree, because there is then no single right answer.

## What makes the worse answer worse

The worse answer reads like the better one and fails on one thing that matters: last year's figure, a neighbouring interval, the wrong company's registration number, a hashrate in the wrong unit,
an LEI passed off as the national registration number, a same-name customer treated as a sanctions hit despite a different birth year, or maintenance counted as downtime.

## Checks before upload

Length limits, no identical answers, no repeated prompt, and no two prompts in a batch above 0.70 to 0.80 word-trigram overlap. A small pilot goes up first for each intent, and the questions
are rewritten when the material check holds them.

## Third re-check, 30 December 2026

The samples below leave out every row that was sampled on 26 or 29 December, so these are new rows (sanctions and SEC financial rows were checked in full).

| Material | Checked | Rows in set | Mismatches | Could not be fetched |
|---|---:|---:|---:|---:|
| Sanctions screening, against a fresh OFAC SDN file | 1,008 | 1,008 | 0 | 0 |
| SEC financial data, all rows | 288 | 288 | 0 (4 with a gap at the cited link) | 0 |
| Game results | 200 | 1,466 | 0 | 0 |
| Company registry | 100 | 1,268 | 0 | 0 |
| Weather | 100 | 1,500 | 0 | 0 |
| SEC filing dates | 100 | 969 | 0 | 0 |
| Chain TVL | 100 | 518 | 0 | 0 |
| Stablecoin transfers | 94 | 313 | 0 | 6 |
| Transaction lookups | 93 | 394 | 0 | 7 |
| CVSS lookups | 30 | 560 | 0 | 0 |

**Four SEC rows cite a link that does not list their period.** SEC's `companyconcept` endpoint, the source link in those rows, leaves out the fiscal year in question for Altus Power (long-term debt), Qorvo (research and development), Primech (revenues) and Equitable Financial Life Insurance Company of America (net income). SEC's `frames` endpoint shows all four with the same value and accession number. `companyfacts` also confirms the Qorvo and Primech values, but not the other two. The generator read `frames`, so for Altus Power and Equitable this is the same source again, not a second one. A reviewer who follows the cited link for these rows should use `frames` instead.

## Second re-check, 29 December 2026

**Power prices are now covered.** energy-charts.info, the source named in those rows, still did not answer, so all 192 rows were compared with SMARD, the German regulator's market data site, which the generator did not use. All 192 prices match to the cent, in all six bidding zones (DE-LU, AT, FR, NL, CH, CZ). The day's averages quoted next to the prices were not compared.

The other sources were sampled again with a new random seed:

| Material | Checked | Rows in set | Mismatches | Could not be fetched |
|---|---:|---:|---:|---:|
| Sanctions screening, against a fresh OFAC SDN file | 1,008 | 1,008 | 0 | 0 |
| Day-ahead power prices, against SMARD | 192 | 192 | 0 | 0 |
| Game results | 120 | 1,466 | 0 | 0 |
| Company registry | 60 | 1,268 | 0 | 0 |
| Weather | 60 | 1,500 | 0 | 0 |
| SEC filing dates | 60 | 969 | 0 | 0 |
| SEC financial data | 60 | 288 | 0 | 0 |
| Chain TVL | 60 | 518 | 1 | 0 |
| Transaction lookups | 59 | 394 | 0 | 1 |
| Stablecoin transfers | 59 | 313 | 0 | 1 |
| CVSS lookups | 15 | 560 | 0 | 0 |

The TVL mismatch is again a revision at the source: DefiLlama now shows $120.7 million for Stellar on 24 July 2025, and the row has $123.7 million.

## Reference re-check, 26 December 2026

References were checked again with a separate script that does not share code with the generators. Computed cases were worked out again from the question text. Everything else was fetched again from the source, not read from the copy used on 22 December. Samples are random with a fixed seed and were drawn from all generated rows, whether accepted or held.

| Material | Checked | Rows in set | Mismatches | Could not be fetched |
|---|---:|---:|---:|---:|
| Sanctions screening, against a fresh OFAC SDN file | 1,008 | 1,008 | 0 | 0 |
| Vulnerability triage, order recomputed from the policy in the question | 800 | 800 | 0 | 0 |
| Unemployment rates, against a fresh World Bank download | 708 | 713 | 0 | 5 |
| Hashprice, recomputed | 560 | 560 | 0 | 0 |
| Three-way matches, recomputed | 420 | 420 | 0 | 0 |
| Invoice and ledger cases, recomputed | 405 | 405 | 17 | 0 |
| SLA cases, recomputed | 309 | 309 | 0 | 0 |
| Stock cases, recomputed | 200 | 200 | 0 | 0 |
| Game results | 120 | 1,466 | 0 | 0 |
| Company registry | 60 | 1,268 | 0 | 0 |
| Weather | 60 | 1,500 | 0 | 0 |
| Chain TVL | 60 | 518 | 1 | 0 |
| Transaction lookups | 58 | 394 | 0 | 2 |
| Stablecoin transfers | 56 | 313 | 0 | 4 |
| SEC financial data | 25 | 288 | 0 | 0 |
| SEC filing dates | 25 | 969 | 0 | 0 |
| CVSS lookups | 7 | 560 | 0 | 0 |

Not re-checked that day: day-ahead power prices (the source did not answer; done on 29 December, below) and validator state (only 5 rows accepted).

**The 17 invoice mismatches are one cent each.** Net x VAT rate lands exactly on half a cent and the reference rounds it down, where ordinary commercial rounding goes up. The ledger entry and payments in those cases follow the same rounding, so under half-up rounding a case marked reconciled would be a cent short.

**The TVL mismatch is a revision at the source.** DefiLlama now shows $141.1 million for Soneium on 25 June 2025; the row has $130.5 million. Other TVL rows can drift the same way.

The script contains question wording, so it is available to reviewers privately, like the generators.

## Known limits

- Rows within an intent share question templates. The entity, date, figures and case type change; the phrasing often does not.
- Coverage is deep in about 18 intents, not wide across the catalogue.
- Weather references are ERA5 reanalysis for the local day. A single station can differ by a degree or two, and the row says so.
- In weather rows the forecast being checked is hypothetical; the observed values are real.
- Early pilots had weaker wording. Some of those rows were held or rejected as off-intent, and they remain visible at the address above.

## Protected content

Prompts, references and the generators that could rebuild them are not published here, because half of each pool is hidden test material. Reviewers can get them through the private review path.

`evidence/` has a request made through Telegraph MCP, with its receipt. The answer matched the World Bank series used for the unemployment rows.
