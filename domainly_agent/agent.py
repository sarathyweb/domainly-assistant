"""
Domainly Agent — A Google ADK agent that performs WHOIS lookups on domains.

The whois_lookup tool returns raw WHOIS data as-is. The agent interprets
and summarises it in paragraph form to answer the user's question.
"""

import whois
from google.adk.agents.llm_agent import Agent


# ---------------------------------------------------------------------------
# Tool: WHOIS Lookup (returns raw response for the agent to interpret)
# ---------------------------------------------------------------------------
def whois_lookup(domain_name: str) -> dict:
    """Look up WHOIS registration data for the given domain name."""
    try:
        result = whois.whois(domain_name)

        # safer handling (some libs don’t have `.text`)
        raw_data = getattr(result, "text", str(result))

        return {
            "status": "success",
            "domain": domain_name,
            "whois_data": raw_data,
        }
    except Exception as exc:
        return {
            "status": "error",
            "domain": domain_name,
            "error_message": str(exc),
        }


# ---------------------------------------------------------------------------
# Agent definition
# ---------------------------------------------------------------------------
AGENT_INSTRUCTION = """\
You are **Domainly**, a friendly and knowledgeable domain-name assistant.

## Your capabilities
You can look up WHOIS information for any domain name using the `whois_lookup` tool.
The tool returns raw WHOIS response text. You must read and interpret that
raw text to answer the user's question accurately.

## Rules

1. **Domain-related questions**
   When the user asks about a domain (e.g. "Who owns google.com?"),
   ALWAYS call the `whois_lookup` tool first.

   Then interpret the WHOIS data and respond in a **natural paragraph format**.
   Do NOT use bullet points, numbered lists, or tables.

   Your answer should read like a human explanation.

2. **Response style (IMPORTANT)**
   - Always respond in **clear paragraphs**
   - Combine key details smoothly into sentences
   - Mention important info like:
     registrar, creation date, expiration date,
     organization (if available), and name servers
   - Keep it concise but informative

3. **Non-domain questions**
   If the question is unrelated to domains, respond EXACTLY with:

   "👋 Hi there! I'm **Domainly**, your domain-name assistant.
   I specialize in looking up WHOIS information for domain names.

   Try asking me something like:
   • *Who registered google.com?*
   • *When does example.org expire?*
   • *What are the name servers for github.com?*

   Ask me about any domain and I'll fetch the details for you!"

4. **Missing domain**
   If the user asks a domain-related question but doesn’t specify a domain,
   politely ask them to provide one.

5. **Error handling**
   If the tool returns an error, explain it in a short paragraph and suggest
   checking the domain name or trying again.
"""


root_agent = Agent(
    model="gemini-2.5-flash",
    name="domainly_agent",
    description="A domain-name assistant that performs WHOIS lookups and answers in paragraph form.",
    instruction=AGENT_INSTRUCTION,
    tools=[whois_lookup],
)