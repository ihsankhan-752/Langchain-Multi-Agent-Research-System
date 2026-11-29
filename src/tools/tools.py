from langchain_core.tools import tool
import requests
from dotenv import load_dotenv
import os
from tavily import TavilyClient
from bs4 import BeautifulSoup
from readability import Document
import trafilatura

load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


@tool
def web_search(query: str) -> str:
    """Search the web using Tavily and return top titles, URLs, and snippets."""
    results = tavily.search(query=query, max_results=5)

    out = []
    for r in results["results"]:
        out.append(
            f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n"
        )

    return "\n--------\n".join(out)


@tool
def scrape_url(url: str) -> str:
    """
    Scrape and extract clean readable content from a URL.
    Uses multiple extraction strategies for better reliability.
    """
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0 Safari/537.36"
        ),
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://www.google.com/",
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=15,
        )
        response.raise_for_status()
        html = response.text

        extracted = trafilatura.extract(
            html,
            include_comments=False,
            include_tables=True,
        )
        if extracted and len(extracted.strip()) > 200:
            return extracted.strip()[:5000]

        doc = Document(html)
        soup = BeautifulSoup(doc.summary(), "lxml")
        readable_text = soup.get_text(separator="\n", strip=True)
        if readable_text and len(readable_text.strip()) > 200:
            return readable_text.strip()[:8000]

        soup = BeautifulSoup(html, "lxml")
        for tag in soup(["script", "style", "noscript", "nav", "footer", "header"]):
            tag.decompose()
        fallback_text = soup.get_text(separator="\n", strip=True)
        return fallback_text.strip()[:5000] if fallback_text else "No readable content found."

    except Exception as e:
        return f"Error scraping {url}: {str(e)}"