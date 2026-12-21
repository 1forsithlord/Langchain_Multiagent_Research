# LangChain Multi-Agent Research System

An autonomous multi-agent research pipeline that searches the web, scrapes and extracts page content, writes a structured research report, and critiques the final report.

Built with **LangChain**, **Ollama (local LLM)**, **Tavily Search**, **BeautifulSoup / Trafilatura**, and **Streamlit**.

---

## Architecture

```text
Research Topic
      │
      ▼
[ Search Agent ] ──► Tool 1: Tavily API (live web results)
      │
      ▼
state["search_results"]
      │
      ▼
[ Reader Agent ] ──► Tool 2: BeautifulSoup + Trafilatura (scrape pages)
      │
      ▼
state["scraped_content"]
      │
      ├──────────────► [ Writer Chain ] ──► state["report"]
      │                       │
      │                       ▼
      └──────────────► [ Critic Chain ] ──► state["critique"]
                              │
                              ▼
                        Final Output
```

---

## Setup

```bash
conda create -n langagent python=3.11 -y
conda activate langagent
pip install -r requirements.txt
ollama pull qwen3:8b
```

Create `.env` in the project root:

```env
TAVILY_API_KEY=your_tavily_key_here
```

---

## Run

CLI:

```bash
python main.py
```

Streamlit UI:

```bash
streamlit run app.py
```

---

## Project Structure

```text
src/
├── agents/agents.py      # LLM, search/reader agents, writer/critic chains
├── pipelines/pipeline.py # run_research_pipeline(topic)
└── tools/tools.py        # web_search, scrape_url
app.py                    # Streamlit UI
main.py                   # CLI entry point
requirements.txt
.streamlit/config.toml    # dark/gold theme
```