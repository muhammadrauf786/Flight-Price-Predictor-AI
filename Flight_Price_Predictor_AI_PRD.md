# Product Requirements Document (PRD)

**Project Title:** Flight Price Predictor AI
**Category:** Python - Advanced Scrapers & Automation
**Target Audience:** Travelers, Digital Nomads.

## 1. Executive Summary & Objective
The "Flight Price Predictor AI" scrapes flight aggregator data (like Google Flights or Skyscanner) for a specific route over 30 days. It feeds the historical pricing data into an AI model (or statistical model) to predict whether the user should "Buy Now" or "Wait", estimating future price drops.

## 2. Core Features & Capabilities
- **Data Collection:** Automated daily script to scrape current flight prices for a given destination.
- **Time Series Analysis:** Uses Pandas to structure the historical price data.
- **AI Recommendation:** The LLM acts as a travel agent, analyzing the price trend and upcoming holidays to provide a confidence score on whether the price will drop.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Automated Daily Scraper & Forecasting.
- **Dependencies:** `playwright`, `pandas`, `openai`, `python-dotenv`.

### 3.1 Required Directory Structure
```text
Flight_Price_Predictor_AI/
├── Flight_Price_Predictor_AI_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── flight_scraper.py
│   ├── data_manager.py
│   └── forecaster.py
└── tests/
    ├── __init__.py
    └── test_flight_data.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Travel/Finance" style. Includes a "White-Hat Educational Disclaimer".
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Init Flight Price Predictor`.
  - **Commit 2:** Message: `Add Playwright scraper for flight aggregators`.
  - **Commit 3:** Message: `Add LLM trend analysis and Pandas data management`.

## 5. Security & Edge Cases
- **Dynamic DOM:** Flight websites have incredibly complex, randomized CSS classes. The scraper must rely on XPATHs or relative DOM positioning (e.g., finding the text "Non-stop" and traversing up) rather than brittle class names.
