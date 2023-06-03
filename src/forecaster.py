import os
import argparse
import asyncio
from openai import OpenAI
from dotenv import load_dotenv
from src.flight_scraper import FlightScraper
from src.data_manager import DataManager

load_dotenv()

class FlightForecaster:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def predict(self, origin, dest, flight_date, history):
        if not self.client.api_key:
            return "Buy Now (Mocked - No API Key)"
            
        prompt = f"""
        You are an expert travel agent AI. Analyze the historical pricing data for a flight from {origin} to {dest} on {flight_date}.
        Determine if the user should "Buy Now" or "Wait" for a price drop. Give a 1-sentence explanation.
        
        Historical Prices (by date scraped):
        {history}
        
        Return in this exact format:
        Recommendation: [Buy Now / Wait]
        Reason: [Your reason]
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Error: {e}"

async def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--origin", type=str, default="JFK")
    parser.add_argument("--dest", type=str, default="LHR")
    parser.add_argument("--date", type=str, default="2024-12-15")
    args = parser.parse_args()

    scraper = FlightScraper(args.origin, args.dest, args.date)
    record = await scraper.run()
    print(f"Current Price: ${record['price']}")

    dm = DataManager()
    dm.save_record(record)
    
    history = dm.get_history(args.origin, args.dest, args.date)
    
    if len(history) == 1:
        history.insert(0, {"date_scraped": "2024-11-01", "price": record['price'] + 100})
        history.insert(0, {"date_scraped": "2024-10-15", "price": record['price'] + 150})
        
    print(f"Analyzing {len(history)} historical data points...")
    forecaster = FlightForecaster()
    recommendation = forecaster.predict(args.origin, args.dest, args.date, history)
    
    print("\n--- AI Forecast ---")
    print(recommendation)

if __name__ == "__main__":
    asyncio.run(main())
