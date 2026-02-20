import requests
from bs4 import BeautifulSoup
import csv

base_url = "http://quotes.toscrape.com/page/{}/"

all_quotes = []

# Loop through first 10 pages (site has 10 pages)
for page in range(1, 11):
    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("span", class_="text")
    authors = soup.find_all("small", class_="author")

    for q, a in zip(quotes, authors):
        all_quotes.append([q.text, a.text])

# Save all quotes to CSV
with open("quotes.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["Quote", "Author"])
    writer.writerows(all_quotes)

print(f"✅ Scraped {len(all_quotes)} quotes across all pages and saved to quotes.csv")