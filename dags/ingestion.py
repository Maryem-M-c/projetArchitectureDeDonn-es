import os
import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin

from datetime import datetime

BASE_URL = "https://www.hespress.com"
HEADERS = {"User-Agent": "Mozilla/5.0"}

def scrape_news(max_articles=20):

    response = requests.get(BASE_URL, headers=HEADERS, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    articles = []
    seen = set()

    for a in soup.find_all("a"):

        title = a.get_text(strip=True)
        href = a.get("href")

        if not href or not title:
            continue

        # normalize URL
        url = urljoin(BASE_URL, href)

        # filters
        if url in seen:
            continue

        if len(title) < 40 or len(title) > 120:
            continue

        seen.add(url)

        try:
            res = requests.get(url, headers=HEADERS, timeout=10)
            soup_article = BeautifulSoup(res.text, "html.parser")

            paragraphs = soup_article.find_all("p")
            content = " ".join([p.get_text(strip=True) for p in paragraphs])

            if len(content) < 100:
                continue

            articles.append({
                "title": title,
                "content": content[:1500],
                "url": url,
                "source": "Hespress",


                "date": datetime.now().strftime("%Y-%m-%d")

            })

            if len(articles) >= max_articles:
                break

        except Exception:
            continue

    return articles


def save_to_lake(data):

    df = pd.DataFrame(data)

    os.makedirs("data_lake/bronze", exist_ok=True)

    file_path = "data_lake/bronze/articles.csv"

    # IMPORTANT: overwrite (not append)
    df.to_csv(file_path, index=False, encoding="utf-8")

    print(f"✅ Saved {len(df)} articles to Data Lake")


if __name__ == "__main__":

    print("Scraping...")
    data = scrape_news()

    if data:
        save_to_lake(data)

    print("✔ Finished")