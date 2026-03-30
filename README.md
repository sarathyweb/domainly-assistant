# Domainly Agent

A domain name assistant built with Google ADK (Agent Development Kit). It performs WHOIS lookups and answers questions about domain registration details in natural language.

## What it does

- Accepts user questions about domain names
- Calls a WHOIS lookup tool to fetch raw registration data
- Uses the LLM to interpret the WHOIS data and respond in paragraph form
- Returns a fixed greeting when the question is unrelated to domains

## Project structure

```
domainly_agent/
  .env            Environment variables (Vertex AI config)
  __init__.py     Package init
  agent.py        Agent definition and WHOIS tool
```

## Setup

1. Make sure you have Python 3.10+ and a virtual environment active.

2. Install dependencies:

```bash
uv pip install google-adk python-whois
```

3. Configure `.env` with your Google Cloud project details. The file is pre-filled if you used `adk create`.

## Running

Start the web UI (recommended for testing):

```bash
adk web
```

Then open http://localhost:8000 in your browser.

Or run in the terminal:

```bash
adk run domainly_agent
```

## Example queries

- "Who owns google.com?"
- "When does github.com expire?"
- "What are the name servers for example.org?"
- "Tell me about openai.com"
