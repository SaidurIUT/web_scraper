# price_scraper.py

from bs4 import BeautifulSoup
from curl_cffi import requests


async def price_scraper(url: str):
    
    # Create a session, send a request, and soupify the HTML
    session = requests.AsyncSession()
    res = await session.get(url, impersonate="chrome")
    soup = BeautifulSoup(res.text, "html.parser")
    print(soup.prettify()[:1000])

if __name__ == "__main__":
    import asyncio

    url = "https://www.amazon.com/dp/B0FFGW3481"
    product_data = asyncio.run(price_scraper(url))