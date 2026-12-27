# Flight Price Predictor AI: Fare History Sketch

A Python sketch of fare tracking: scrape one route, store daily prices in a CSV with Pandas, and ask a language model whether to buy now or wait. The habit is right. The evidence is not yet.

Write-up with honest limits: https://muhammadrauf.com/flight-price-predictor-ai-buy-now-or-wait/

## Honest scope first

This is an educational sketch, not a booking signal. Read this before buying a ticket on its word.

- When the scrape fails or finds no dollar amount, the price becomes an invented 450 dollars, saved into the history CSV as if observed. There is no status or source field to tell invented from real later.
- On the first run, two older prices are invented for the model, 150 and 100 dollars above today, dated October and November 2024. The trend always falls. Nothing labels them in the terminal or the prompt.
- The recorded fare is the smallest dollar token anywhere on the results page. Airline, times, stops, duration, cabin, and baggage are never captured, so a fee or calendar suggestion can become the fare.
- Only dollar tokens count, with no locale or currency set. Prices with cents are skipped. Origin, destination, and date are pasted into the search address without encoding or validation, one way only, defaults in December 2024.
- No consent, captcha, or block page detection, and no check that results match the requested route. The browser presents a spoofed desktop user agent. Check site terms before automated access and prefer official fare APIs or feeds.
- The CSV appends without deduplication or sorting. Exact string matching splits jfk and JFK into separate histories. No timezone, currency, or itinerary identity is stored.
- The verdict is unvalidated model free text from a hardcoded older model. No confidence score, typical range, holiday calendar, or backtest, despite the plan promising confidence. Errors print as forecasts and exit as success.
- Without a key the mock answer is always buy now, and client construction happens before the key check, so a clean machine can raise first.
- No scheduler, watchlist, target price, or drop alert. One manual run, one route, terminal output.
- The old README contained a key shaped value in its setup example, removed here. If it was ever real, revoke and rotate it, because history keeps it.
- Requirements are unpinned and the test runner is missing from them.

## What is in the code

- Flight scraper: headless Chromium page load, dollar token sweep, invented fallback.
- Data manager: CSV append and exact match history lookup with Pandas.
- Forecaster: command line entry point, invented first run history, model buy or wait verdict.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Flight-Price-Predictor-AI.git
cd Flight-Price-Predictor-AI
pip install -r requirements.txt
playwright install chromium
python -m src.forecaster --origin JFK --dest LHR --date "2027-03-15"
```

## Configuration

Environment variable names referenced by the code:

- `OPENAI_API_KEY`

Use placeholders only in documentation, never a real secret or key. Route and price history leave your machine in the model request when a key is set.

## Testing

One test covers saving and reading back a single data manager record. No test covers the scraper, the fallback, first run history, or the forecaster, and the test runner is missing from requirements.

No flight site, browser, dependency, or model was run in the 27 December 2026 check. This README is based on a static trace of the committed source.

## Build order

1. Fail loudly. No fare observed means no row saved. Delete the invented 450 and invented history.
2. Itinerary identity and status with every fare, one card parsed, route and date confirmed.
3. Permission first: terms, robots, official APIs or feeds, honest identification.
4. One row per route per day, sorted, deduplicated, atomic writes, recent window for analysis.
5. Watchlist, scheduler, target price, and drop alerts.
6. Typical range, confidence, validated verdict format, and a backtest against booking immediately.

## Disclaimer

Flight sites may forbid scraping in their terms. Check before automated access, prefer official feeds or APIs, keep frequency gentle, and never present invented fares as observed prices.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Invented fares must never reach the history file, and no verdict ships without confidence and a backtest.

## License

MIT, see [LICENSE](LICENSE).
