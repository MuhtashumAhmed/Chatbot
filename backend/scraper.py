# scraper.py
import requests
from bs4 import BeautifulSoup

# def scrape_website(url: str, max_chars=12000) -> str:
def scrape_website(url: str) -> str:
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }
    try:
        res = requests.get(url, headers=headers, timeout=10)
        if res.status_code != 200:
            print("Failed to fetch:", res.status_code)
            return ""
        
        soup = BeautifulSoup(res.text, "html.parser")
        # Remove script/style/footer/nav
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()
        
        text = soup.get_text(separator=" ")
        text = " ".join(text.split())
        # return text[:max_chars]  # limit to max_chars
        return text  # limit to max_chars
    except Exception as e:
        print("Error scraping website:", e)
        return ""
