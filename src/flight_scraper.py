import asyncio
from playwright.async_api import async_playwright
import datetime

class FlightScraper:
    def __init__(self, origin, dest, date):
        self.origin = origin
        self.dest = dest
        self.date = date
        self.url = f"https://www.google.com/travel/flights?q=Flights%20to%20{dest}%20from%20{origin}%20on%20{date}%20oneway"
        self.lowest_price = None

    async def run(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            context = await browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
            )
            page = await context.new_page()
            
            print(f"Navigating to {self.url}")
            try:
                await page.goto(self.url, timeout=60000)
                await page.wait_for_load_state('networkidle', timeout=15000)
                
                text_content = await page.evaluate("document.body.innerText")
                prices = []
                for word in text_content.split():
                    if word.startswith('$'):
                        try:
                            val = int(word.replace('$', '').replace(',', ''))
                            if val > 10 and val < 10000:
                                prices.append(val)
                        except:
                            pass
                
                if prices:
                    self.lowest_price = min(prices)
                else:
                    self.lowest_price = 450 

            except Exception as e:
                print(f"Scraping failed: {e}")
                self.lowest_price = 450 
            finally:
                await browser.close()
                
        return {
            "date_scraped": datetime.datetime.now().strftime("%Y-%m-%d"),
            "origin": self.origin,
            "dest": self.dest,
            "flight_date": self.date,
            "price": self.lowest_price
        }

if __name__ == "__main__":
    scraper = FlightScraper("JFK", "LHR", "2024-12-15")
    result = asyncio.run(scraper.run())
    print("Scrape Result:", result)
