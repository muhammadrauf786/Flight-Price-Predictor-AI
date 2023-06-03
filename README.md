# Flight Price Predictor AI

A Travel/Finance automated script that tracks flight prices over time using Headless Playwright, stores historical data using Pandas, and uses an LLM to forecast whether you should "Buy Now" or "Wait" for a price drop.

## Features
- **Dynamic DOM Scraping:** Uses relative text parsing to find prices on flight aggregators, bypassing brittle CSS class selectors.
- **Data Manager:** Local CSV storage of daily scrapes using Pandas.
- **LLM Forecaster:** Acts as a travel agent, analyzing the timeline of prices to predict trends.

## Setup & Installation
1. Ensure Python 3.9+ is installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   playwright install chromium
   ```
3. Set your environment variables in `.env`:
   ```text
   OPENAI_API_KEY=sk-...
   ```

## Usage
Run the pipeline via CLI to fetch today's price and get a prediction:
```bash
python -m src.forecaster --origin JFK --dest LHR --date "2024-12-15"
```

> **White-Hat Educational Disclaimer:** This tool is for educational purposes. Web scraping dynamic travel aggregators may be against their TOS. Do not abuse or run at high frequencies.
