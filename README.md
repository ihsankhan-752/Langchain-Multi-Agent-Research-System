Here is a clean, recruiter-ready **`README.md`** tailored specifically to your `Langchain-Multi-Agent-Research-System` repository—covering the 4-stage architecture, multi-strategy web scraping, LCEL chains, and your new **InsightPulse** Streamlit UI.

```markdown
# 🔬 Multi-Agent Deep Research System (`InsightPulse`)

An autonomous 4-stage multi-agent research pipeline built with **LangChain**, **Google Gemini**, **Tavily Search**, and **Streamlit**. Given any research topic, the system discovers live authoritative web sources, extracts full-page article content using a multi-strategy scraper, synthesizes a cited executive research brief, and runs an automated editorial quality audit.

---

## 🏗️ System Architecture

The application combines **autonomous tool-calling agents** (for dynamic web discovery and extraction) with **LCEL (LangChain Expression Language) chains** (for deterministic synthesis and quality evaluation):

```text
[Streamlit UI (InsightPulse)]
              │
              ▼
┌───────────────────────────────┐
│  1. Web Search Agent          │ ──► Tavily Search API (discovers authoritative URLs)
└──────────────┬────────────────┘
               ▼
┌───────────────────────────────┐
│  2. Web Scraper / Reader Agent│ ──► Multi-strategy extractor (Trafilatura -> Readability -> BS4)
└──────────────┬────────────────┘
               ▼
┌───────────────────────────────┐
│  3. Writer Chain (LCEL)       │ ──► Synthesizes structured Markdown report with inline citations
└──────────────┬────────────────┘
               ▼
┌───────────────────────────────┐
│  4. Critic Chain (LCEL)       │ ──► Scores report (/10), highlights strengths & gaps
└───────────────────────────────┘

```

---

## ✨ Key Features

* **Specialized Agent Separation:** Decouples web discovery (`Search Agent`) from deep content extraction (`Reader Agent`) to minimize hallucinations and prevent context overload.
* **Resilient Multi-Strategy Web Scraping:** Extracts clean article text from live URLs using a fallback chain (`trafilatura` → `readability-lxml` → `BeautifulSoup`), gracefully skipping paywalled or blocked pages.
* **LCEL Synthesis & Self-Critique:** Uses `ChatPromptTemplate | ChatGoogleGenerativeAI | StrOutputParser` to draft structured reports and run an automated quality review before delivery.
* **Deployment-Ready Web UI (`app.py`):** Minimal dark-themed Streamlit workspace featuring quick-start topic presets, session report history, one-click `.md` export, and an expandable editorial quality review.

---

## 🛠️ Tech Stack

* **LLM & Orchestration:** Python, `langchain`, `langchain-google-genai` (`gemini-3.5-flash-lite`), LCEL
* **Search & Scraping Tools:** `tavily-python`, `trafilatura`, `readability-lxml`, `beautifulsoup4`, `requests`
* **Frontend UI:** `streamlit`
* **Configuration:** `python-dotenv`

---

## 📁 Project Structure

```text
Langchain-Multi-Agent-Research-System/
├── src/
│   ├── agents/
│   │   └── agents.py          # Search Agent, Reader Agent, Writer & Critic LCEL chains
│   ├── pipelines/
│   │   └── pipeline.py        # End-to-end 4-stage research pipeline orchestrator
│   └── tools/
│       └── tools.py           # web_search (Tavily) & scrape_url tools
├── app.py                     # Streamlit web interface (InsightPulse)
├── main.py                    # CLI entry point for running the pipeline
├── requirements.txt           # Project dependencies
└── .env                       # API keys (not committed)

```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone [https://github.com/YOUR_USERNAME/Langchain-Multi-Agent-Research-System.git](https://github.com/YOUR_USERNAME/Langchain-Multi-Agent-Research-System.git)
cd Langchain-Multi-Agent-Research-System

```

### 2. Create & Activate a Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

```

### 3. Install Dependencies

```bash
pip install -r requirements.txt

```

### 4. Configure Environment Variables

Create a `.env` file in the project root and add your API keys:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
TAVILY_API_KEY=your_tavily_api_key

```

---

## 💻 Usage

### Run the Web Interface (Streamlit)

```bash
streamlit run app.py

```

### Run via CLI

```bash
python main.py

```

---

## 🗺️ Future Improvements

* [ ] Parallel URL scraping using async tool execution (`asyncio` / `httpx`) for faster deep-dives
* [ ] Structured JSON output via Pydantic schemas for programmatic API consumption
* [ ] FastAPI backend wrapper with Server-Sent Events (SSE) for mobile/web client integration

```

*(Note: Remember to replace `YOUR_USERNAME` in the `git clone` URL with your actual GitHub username and ensure `.env` and `venv/` are listed in your `.gitignore` before pushing!)*

```