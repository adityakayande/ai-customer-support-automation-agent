# Architecture

| Component | Responsibility |
|---|---|
| n8n Webhook | Accepts incoming support tickets |
| Normalize & Validate | Validates and normalizes ticket fields |
| OpenRouter | Classifies intent, sentiment and priority; drafts a response |
| Parse & Safety Rules | Validates model output and applies deterministic safety overrides |
| Routing | Directs urgent and uncertain cases to human review |
| Webhook Response | Returns structured triage output |

The LLM interprets language; deterministic code controls safety-critical routing. The current prototype does not send messages, issue refunds, or change orders.