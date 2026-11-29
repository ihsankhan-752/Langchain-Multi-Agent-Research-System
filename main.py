from src.tools.tools import web_search, scrape_url
from rich import print

# results = web_search.invoke("Latest News on AI")
scraped = scrape_url.invoke("https://www.bbc.com/news/topics/ce1qrvleleqt")
print(scraped)