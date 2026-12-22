# 🔬 ResearchMind: Multi-Agent AI Research System

A multi-agent pipeline built with LangChain and Streamlit. Four specialized agents collaborate to research any topic and produce a polished report.

## How it works

| Step | Agent | Role |
|------|-------|------|
| 1 | Search Agent | Finds recent information using the Tavily API |
| 2 | Reader Agent | Scrapes the most relevant pages for deeper content |
| 3 | Writer Chain | Drafts a structured research report |
| 4 | Critic Chain | Reviews the report and gives a score with feedback |

## Tech stack

- Python
- LangChain / LangGraph
- Streamlit (UI)
- Tavily API (web search)
- Groq (LLM via OpenAI-compatible API)

## Setup

1. Download or clone this repository and open the project folder in a terminal.

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   source .venv/bin/activate     # macOS / Linux
   pip install -r requirements.txt
   ```

3. Add your API keys: copy `.env.example` to `.env` and fill in your values.

4. Run the app:
   ```bash
   python -m streamlit run app.py
   ```

   Or run the command-line version:
   ```bash
   python pipeline.py
   ```

## Project structure

```
├── app.py            # Streamlit interface
├── agents.py         # Agent and chain definitions
├── pipeline.py       # Command-line pipeline
├── requirements.txt
├── .env.example
└── README.md
```

## Limitations

- Reports are AI-generated. Verify statistics and citations before relying on them.
- Output quality depends on the search results and the model used.

## Future improvements

- Scrape multiple sources instead of one
- Add source citations with verified links
- Export reports as PDF