# Evaluation material for Telegraph, Season II Part 2

Preference pairs for the Telegraph evaluation pool. Each row has a question, a reference answer, a better answer and a worse answer, uploaded from
`0x45342914DCc8C39Bc9499ca23D329150241296aD` on Ethereum Sepolia.

The idea is simple: **the reference should still be right next month.** Rows ask about a closed period, a mined block, a published record or a finished game, not about "now".
Anyone can check a reference against the source URL stored with the row.

**Demo:** [demo.mp4](demo.mp4) (under 3 minutes, narrated) and its [transcript](demo-transcript.md). To repeat the calculation it shows: `python3 check.py 900000`.

## Inventory

Counts are rows uploaded so far, not rows accepted. The live state of every row is public:
`https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine?submitter=0x45342914DCc8C39Bc9499ca23D329150241296aD`

| Intent | Reference source | Licence or status | Rows uploaded |
|---|---|---|---:|
| `CORPORATE_REGISTRY_LOOKUP_GENERAL` | GLEIF LEI records | CC0 | 1,308 |
| `CRYPTO_TRANSFER_VERIFY_GENERAL` | public JSON-RPC nodes: Ethereum, Base, Arbitrum One, OP Mainnet, Polygon, BNB Chain | chain data | 361 |
| `CVE_LOOKUP_CVSS` | NIST NVD CVSS records with the CISA KEV catalogue | US public domain | 592 |
| `FINANCIAL_DATA_GENERAL` | SEC EDGAR XBRL frames | US public domain | 288 |
| `GAME_RESULT_GENERAL` | MLB Stats API and NHL API | factual results | 1,466 |
| `GRID_POWER_PRICE_GENERAL` | energy-charts.info day-ahead prices | source terms per zone | 192 |
| `INVOICE_LEDGER_RECONCILE_GENERAL` | computed cases, marked synthetic | own work | 871 |
| `MACRO_ECONOMIC_INDICATOR_GENERAL` | World Bank WDI, SL.UEM.TOTL.ZS | CC BY 4.0 | 753 |
| `MINING_HASHPRICE_VERIFY_GENERAL` | mempool.space block data | chain data | 592 |
| `ONCHAIN_TX_LOOKUP_GENERAL` | public JSON-RPC nodes: Ethereum, Base, Arbitrum One, OP Mainnet, Polygon, BNB Chain | chain data | 410 |
| `REGULATORY_FILING_MONITOR_GENERAL` | SEC EDGAR submissions | US public domain | 985 |
| `SANCTIONS_SCREENING_MATCH_GENERAL` | OFAC SDN list | US public domain | 800 |
| `SLA_COMPLIANCE_GENERAL` | computed cases, marked synthetic | own work | 355 |
| `TVL_LOOKUP_GENERAL` | DefiLlama chain TVL | public API | 518 |
| `VALIDATOR_PERFORMANCE_VERIFY_GENERAL` | Ethereum beacon API | chain data | 716 |
| `VULNERABILITY_TRIAGE_GENERAL` | NIST NVD CVSS records with the CISA KEV catalogue | US public domain | 832 |
| `WAREHOUSE_INVENTORY_GENERAL` | computed cases, marked synthetic | own work | 246 |
| `WEATHER_FORECAST_VERIFY_GENERAL` | Open-Meteo historical archive (ERA5), place names from GeoNames | CC BY 4.0 | 1,532 |
| **Total** | | | **12,817** |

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

## Known limits

- Weather references are ERA5 reanalysis for the local day. A single station can differ by a degree or two, and the row says so.
- In weather rows the forecast being checked is hypothetical; the observed values are real.
- Early pilots had weaker wording. Some of those rows were held or rejected as off-intent, and they remain visible at the address above.

## Protected content

Prompts, references and the generators that could rebuild them are not published here, because half of each pool is hidden test material. Reviewers can get them through the private review path.

`evidence/` has a request made through Telegraph MCP, with its receipt. The answer matched the World Bank series used for the unemployment rows.
