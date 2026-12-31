# Atlantis status (SIMULATION ONLY)

Last run: 2026-12-31T20:26:01+00:00 · last bar: 2026-12-30 · mode: **RUNNING** · Claude API spend this month: **$8.58**

| Account | Strategy | Equity $ | Return % | Fills | Open positions | Max drawdown % |
|---|---|---|---|---|---|---|
| A | Trend 12m · conservative | 200.00 | +0.00 | 0 | 0 | 0.0 |
| B | Trend 12m · min ticket | 263.54 | +31.77 | 6 | 4 | -21.5 |
| C | Breakout 55/20 · conservative | 200.00 | +0.00 | 0 | 0 | 0.0 |
| D | Breakout 55/20 · min ticket | 362.23 | +81.11 | 6 | 4 | -8.7 |
| E | Atlantis Adaptive · multi-asset, self-learning | 189.41 | -5.29 | 3 | 2 | -10.3 |
| F | Atlantis Intraday · hourly, news + daily/weekly context | 201.64 | +0.82 | 57 | 0 | -7.8 |
| G | Atlantis AI team · research agents decide, Atlantis approves | 193.62 | -3.19 | 4 | 0 | -4.6 |

## Open positions

| Account | Name | Qty | Value $ | P&L $ |
|---|---|---|---|---|
| B | Euro / US dollar | -1000.0 | 1189.88 | 67.69 |
| B | British pound / US dollar | -1000.0 | 1335.29 | 33.92 |
| B | US dollar / Japanese yen | 1000.0 | 999.98 | 30.41 |
| B | Australian dollar / US dollar | -1000.0 | 676.86 | 14.62 |
| D | Euro / US dollar | -1000.0 | 1189.88 | 67.69 |
| D | Australian dollar / US dollar | -1000.0 | 736.48 | 44.43 |
| D | British pound / US dollar | -1000.0 | 1369.35 | 50.95 |
| D | US dollar / Japanese yen | 1000.0 | 999.99 | 13.61 |
| E | Nikkei 225 index (Japan) | 0.4 | 148.44 | -0.89 |
| E | WTI crude oil | 1.0 | 77.27 | -9.2 |

## Last fills

| Time | Account | Symbol | Side | Qty | Price |
|---|---|---|---|---|---|
| 2026-11-30T17:00:00+00:00 | F | USA500IDXUSD | SELL | 0.1 | 7334.068 |
| 2026-11-30T21:00:00+00:00 | F | JPNIDXJPY | SELL | 0.5 | 59927.366 |
| 2026-12-04T03:00:00+00:00 | F | JPNIDXJPY | BUY | 0.3 | 60847.583 |
| 2026-12-07T01:00:00+00:00 | F | JPNIDXJPY | SELL | 0.3 | 59797.468 |
| 2026-12-10T16:00:00+00:00 | F | JPNIDXJPY | BUY | 0.3 | 59067.481 |
| 2026-12-11T13:00:00+00:00 | F | JPNIDXJPY | SELL | 0.3 | 57940.519 |
| 2026-11-20T00:00:00+00:00 | G | USA500IDXUSD | BUY | 0.1 | 7172.746 |
| 2026-11-20T09:00:00+00:00 | G | USA500IDXUSD | SELL | 0.1 | 7149.986 |
| 2026-11-20T12:00:00+00:00 | G | USA500IDXUSD | BUY | 0.1 | 7133.616 |
| 2026-11-20T16:00:00+00:00 | G | USA500IDXUSD | SELL | 0.1 | 7092.545 |

## Checks

- **WARN** data:spread_outlier: EURUSD 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: EURUSD 2026-12-25 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: GBPUSD 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: EURUSD 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: EURUSD 2026-12-25 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: GBPUSD 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: USDCHF 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: USDCAD 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: NVDAUSUSD 2026-11-27 close spread > 10x trailing same-weekday median
- **WARN** data:return_outlier: NVDAUSUSD 2026-11-23 |log return| > 8 robust sigma
- **WARN** data:spread_outlier: EURUSD 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: EURUSD 2026-12-25 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: GBPUSD 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: USDCHF 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: USDCAD 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: NVDAUSUSD 2026-11-27 close spread > 10x trailing same-weekday median
- **WARN** data:return_outlier: NVDAUSUSD 2026-11-23 |log return| > 8 robust sigma
- **CRITICAL** prediction_ledger_append_only:F: earlier predictions changed: record 25543 of 26219 (resolution 2026-12-24T15:00:00+00:00:USA500IDXUSD) brier_final: 0.24275329000000004 -> 0.25734314410000003; stored ledger kept
- **WARN** data:spread_outlier: EURUSD 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: EURUSD 2026-12-25 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: GBPUSD 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: USDCHF 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: USDCAD 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: NVDAUSUSD 2026-11-27 close spread > 10x trailing same-weekday median
- **WARN** data:return_outlier: NVDAUSUSD 2026-11-23 |log return| > 8 robust sigma
