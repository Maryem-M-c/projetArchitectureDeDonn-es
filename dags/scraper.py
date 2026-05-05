import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "https://www.hespress.com"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(base_url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

data = []

# récupération des articles
for a in soup.find_all("a"):
    title = a.get_text(strip=True)
    url = a.get("href")

    if url and title and 30 < len(title) < 120 and url.startswith("https"):
        try:
            res = requests.get(url, headers=headers)
            soup_article = BeautifulSoup(res.text, "html.parser")

            # ---------------- TITLE ----------------
            article_title = title

            # ---------------- CONTENT ----------------
            paragraphs = soup_article.find_all("p")
            content = "\n".join([p.get_text(strip=True) for p in paragraphs])

            # ---------------- DATE ----------------
            date = None
            meta_date = soup_article.find("meta", {"property": "article:published_time"})
            if meta_date:
                date = meta_date.get("content")

            # ---------------- AUTHOR ----------------
            author = None
            meta_author = soup_article.find("meta", {"name": "author"})
            if meta_author:
                author = meta_author.get("content")

            # ---------------- CATEGORY ----------------
            category = url.split("/")[3] if len(url.split("/")) > 3 else "unknown"

            # ---------------- SOURCE ----------------
            source = "Hespress"

            # ---------------- STORE ----------------
            data.append({
                "title": article_title,
                "author": author,
                "date": date,
                "category": category,
                "content": content[:1000],
                "source": source,
                "url": url
            })

        except:
            continue

# sauvegarde
df = pd.DataFrame(data)
df.to_csv("news_dataset.csv", index=False, encoding="utf-8")

print("Dataset créé avec succès ✅")