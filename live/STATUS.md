# Atlantis status (SIMULATION ONLY)

Last run: 2027-01-02T03:42:29+00:00 · last bar: 2026-12-31 · mode: **RUNNING** · Claude API spend this month: **$0.65**

| Account | Strategy | Equity $ | Return % | Fills | Open positions | Max drawdown % |
|---|---|---|---|---|---|---|
| A | Trend 12m · conservative | 200.00 | +0.00 | 0 | 0 | 0.0 |
| B | Trend 12m · min ticket | 264.93 | +32.46 | 6 | 4 | -21.5 |
| C | Breakout 55/20 · conservative | 200.00 | +0.00 | 0 | 0 | 0.0 |
| D | Breakout 55/20 · min ticket | 363.61 | +81.81 | 6 | 4 | -8.7 |
| E | Atlantis Adaptive · multi-asset, self-learning | 194.97 | -2.51 | 4 | 2 | -10.3 |
| F | Atlantis Intraday · hourly, news + daily/weekly context | 201.64 | +0.82 | 57 | 0 | -7.8 |
| G | Atlantis AI team · research agents decide, Atlantis approves | 193.62 | -3.19 | 4 | 0 | -4.6 |

## Open positions

| Account | Name | Qty | Value $ | P&L $ |
|---|---|---|---|---|
| B | Euro / US dollar | -1000.0 | 1190.21 | 68.02 |
| B | British pound / US dollar | -1000.0 | 1335.91 | 34.54 |
| B | US dollar / Japanese yen | 1000.0 | 999.88 | 30.46 |
| B | Australian dollar / US dollar | -1000.0 | 677.34 | 15.1 |
| D | Euro / US dollar | -1000.0 | 1190.21 | 68.02 |
| D | Australian dollar / US dollar | -1000.0 | 736.96 | 44.91 |
| D | British pound / US dollar | -1000.0 | 1369.97 | 51.57 |
| D | US dollar / Japanese yen | 1000.0 | 999.88 | 13.65 |
| E | Nikkei 225 index (Japan) | 0.4 | 147.4 | -1.91 |
| E | WTI crude oil | 2.0 | 161.19 | -2.6 |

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
- **CRITICAL** prediction_ledger_append_only:E: earlier predictions changed: record 91464 of 98386 (resolution 2026-04-24T00:00:00+00:00:DEUIDXEUR) fwd_log_return: 0.002071013545986891 -> 0.001914931206220094; stored ledger kept
- **WARN** data:spread_outlier: EURUSD 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: EURUSD 2026-12-25 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: GBPUSD 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: USDCHF 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: USDCAD 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: NVDAUSUSD 2026-11-27 close spread > 10x trailing same-weekday median
- **WARN** data:return_outlier: NVDAUSUSD 2026-11-23 |log return| > 8 robust sigma
- **CRITICAL** prediction_ledger_append_only:F: earlier predictions changed: record 1 of 26219 (resolution 2026-11-06T20:00:00+00:00:AAPLUSUSD) brier_final: 0.23841735840000006 -> 0.23845642239999998; stored ledger kept
- **WARN** data:spread_outlier: EURUSD 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: EURUSD 2026-12-25 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: GBPUSD 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: USDCHF 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: USDCAD 2026-12-24 close spread > 10x trailing same-weekday median
- **WARN** data:spread_outlier: NVDAUSUSD 2026-11-27 close spread > 10x trailing same-weekday median
- **WARN** data:return_outlier: NVDAUSUSD 2026-11-23 |log return| > 8 robust sigma
