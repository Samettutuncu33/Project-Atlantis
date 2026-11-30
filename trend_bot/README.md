# Trend bot (Alpaca, paper by default)
Runs daily from GitHub Actions (`.github/workflows/trend-bot.yml`). No server, no computer.
Setup: create a free Alpaca paper account, then in the repo Settings > Secrets and variables > Actions add
secrets `ALPACA_KEY`, `ALPACA_SECRET` (paper keys) and optionally variable `MAX_CAPITAL` (default 1000).
Run it now: Actions tab > trend-bot > Run workflow. Trades are logged in `trend_bot/trades_log.csv`.
Paper only unless `ALPACA_LIVE=1` and `LIVE_CONFIRM` are set in the workflow on purpose.
