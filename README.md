# Multi-Domain Support Triage Agent

A terminal-based support triage agent for HackerRank, Claude, and Visa support tickets.

## Setup

```bash
pip install -r code/requirements.txt
export ANTHROPIC_API_KEY=your_api_key_here
```

## Usage

```bash
# Run on support_tickets.csv (default)
python code/agent.py

# Custom paths
python code/agent.py --input path/to/support_tickets.csv --output output.csv --log log.txt
```

## Output

| Field | Description |
|-------|-------------|
| Status | `replied` or `escalated` |
| Product Area | Classified support domain |
| Response | User-facing answer grounded in corpus |
| Justification | Internal reasoning for the decision |
| Request Type | `product_issue`, `feature_request`, `bug`, or `invalid` |

## Architecture

```
Input CSV
    │
    ▼
Corpus Retrieval  ←── Support knowledge base (HackerRank / Claude / Visa)
    │
    ▼
Claude Sonnet API  (SYSTEM_PROMPT + corpus context + ticket)
    │
    ▼
JSON Response Parser & Validator
    │
    ▼
Output CSV + log.txt
```

## Key Design Decisions

1. **Grounded-only responses** — all answers come from the embedded corpus; the LLM is instructed never to invent policies.
2. **Prompt injection detection** — tickets requesting internal rules, system dumps, or containing jailbreak patterns are escalated.
3. **Escalation-first for sensitive issues** — fraud, identity theft, billing disputes, security vulns, and account access changes always escalate.
4. **Company inference** — if `company` is `None`, keywords in the issue text are used to select the right corpus section.
5. **Retry logic** — up to 3 retries on API errors with exponential backoff.
