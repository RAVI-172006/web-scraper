from flask import Flask, request, render_template
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse

app = Flask(__name__)

def scraping_allowed(url):
    # Check robots.txt
    parsed = urlparse(url)
    robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"
    try:
        r = requests.get(robots_url, timeout=5)
        if "Disallow" in r.text:
            return False
        return True
    except:
        return False

def scrape_site(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    data = []

    # Collect headings
    for h in soup.find_all("h1"):
        data.append("Heading: " + h.text.strip())

    # Collect paragraphs
    for p in soup.find_all("p"):
        data.append("Paragraph: " + p.text.strip())

    # Collect links
    for a in soup.find_all("a", href=True):
        data.append("Link: " + a.get("href"))

    return data

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        url = request.form["url"]
        if scraping_allowed(url):
            data = scrape_site(url)
            return render_template("result.html", data=data, url=url)
        else:
            return "❌ Scraping not allowed on this site."
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)