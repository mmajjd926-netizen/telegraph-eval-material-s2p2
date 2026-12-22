# Demo transcript

Text version of [demo.mp4](demo.mp4).

## What it is

This is evaluation material for the Telegraph pool, Season Two, Part Two. Each row has a question, a reference answer, a better answer and a worse one. One rule shapes all of it. The reference should still be right next month. So the questions are about closed periods, mined blocks, published records and finished games. They are never about right now.

## Sources

The references come from public records. The Open Meteo archive for forecast checks. League statistics for finished games. GLEIF for company records, EDGAR for filing dates, the National Vulnerability Database and the CISA list for triage, and the OFAC list for sanctions screening. Business cases, such as invoices, are computed and marked synthetic. No language model writes or edits a value. These numbers are rows uploaded, not rows accepted.

## One example

Here is one example, made for this video. It is not in the pool. What was the Bitcoin hash price at block nine hundred thousand? The question gives the difficulty and the block reward, so everything needed is there. The better answer is about forty nine thousand, seven hundred and ninety sats per petahash per day. The worse answer uses the right method but the wrong unit, so it is a thousand times too high. A judge has to notice that.

## Recomputing a reference

Anyone can check the reference. This script reads the same block from the public mempool dot space interface and repeats the calculation. Difficulty gives the implied network hash rate, about nine hundred and nine exahashes per second. Reward, times one hundred and forty four blocks a day, divided by that hash rate, gives the same number.

## A request through Telegraph MCP

This is a real request through the Telegraph MCP server, on the Sepolia test network. The question is the unemployment rate in Portugal in twenty nineteen. The network routed it to a miner, which answered six point four two percent. That matches the World Bank series used for our unemployment rows. The request cost one cent of test USDC, and the receipt is in the repository.

## What the material check changed

The pool has a material check, and it improved the questions. The first weather rows only asked for the temperatures on a past day. Three of twelve passed, because the intent is about verifying a forecast. Adding a forecast to verify brought that to eight of sixteen. Naming the coordinates and the public archive brought it to sixty two of sixty three. So every intent starts with a small pilot, and the wording is fixed before the rest goes up.

## Limits and how to check

Some limits. Weather references are reanalysis, so a single station can differ by a degree or two. The forecasts being checked are hypothetical, while the observed values are real. And some early pilots were held or rejected. The state of every row is public at this address. The prompts and generators are not public, because half of each pool is hidden test material. Reviewers can ask for them. Thanks for watching.
