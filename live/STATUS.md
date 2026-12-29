# Atlantis status (SIMULATION ONLY)

Last run: 2026-12-29T16:40:41+00:00 · last bar: 2026-12-28 · mode: **RUNNING** · Claude API spend this month: **$7.52**

| Account | Strategy | Equity $ | Return % | Fills | Open positions | Max drawdown % |
|---|---|---|---|---|---|---|
| A | Trend 12m · conservative | 200.00 | +0.00 | 0 | 0 | 0.0 |
| B | Trend 12m · min ticket | 237.00 | +18.50 | 6 | 4 | -21.5 |
| C | Breakout 55/20 · conservative | 200.00 | +0.00 | 0 | 0 | 0.0 |
| D | Breakout 55/20 · min ticket | 335.66 | +67.83 | 6 | 4 | -8.7 |
| E | Atlantis Adaptive · multi-asset, self-learning | 192.09 | -3.96 | 3 | 2 | -10.3 |
| F | Atlantis Intraday · hourly, news + daily/weekly context | 201.64 | +0.82 | 57 | 0 | -7.8 |
| G | Atlantis AI team · research agents decide, Atlantis approves | 193.62 | -3.19 | 4 | 0 | -4.6 |

## Open positions

| Account | Name | Qty | Value $ | P&L $ |
|---|---|---|---|---|
| B | Euro / US dollar | -1000.0 | 1178.48 | 56.29 |
| B | British pound / US dollar | -1000.0 | 1325.26 | 23.89 |
| B | US dollar / Japanese yen | 1000.0 | 999.99 | 28.69 |
| B | Australian dollar / US dollar | -1000.0 | 673.29 | 11.05 |
| D | Euro / US dollar | -1000.0 | 1178.48 | 56.29 |
| D | Australian dollar / US dollar | -1000.0 | 732.91 | 40.86 |
| D | British pound / US dollar | -1000.0 | 1359.32 | 40.92 |
| D | US dollar / Japanese yen | 1000.0 | 999.98 | 11.85 |
| E | Nikkei 225 index (Japan) | 0.4 | 148.52 | -1.07 |
| E | WTI crude oil | 1.0 | 80.09 | -6.38 |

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
