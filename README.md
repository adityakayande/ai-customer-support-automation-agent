# AI Customer Support Automation Agent

<img width="1613" height="893" alt="image(2)" src="https://github.com/user-attachments/assets/369e38c6-67d5-4aee-9668-96e6671d2cca" />


An AI-assisted customer-support workflow built with **n8n** and **OpenRouter**. It accepts incoming support tickets, classifies intent and sentiment, drafts a contextual response, and routes sensitive or uncertain cases for human review.

> **Project status:** Initial scaffold. Configure credentials, import the workflow, and complete the end-to-end tests before describing it as production-ready.

## Goals

- Reduce repetitive customer-support triage.
- Produce consistent, structured ticket analysis.
- Draft responses grounded in supplied order and policy data.
- Escalate sensitive, high-risk, or uncertain requests to a human.
- Keep an auditable record of each ticket decision.

## Architecture

```text
Customer / support form
        |
        v
     n8n Webhook
        |
        v
Validate and normalize ticket
        |
        v
OpenRouter chat-completions API
        |
        v
Parse and validate structured result
        |
        v
Deterministic safety / routing rules
      /   |    \
     /    |     \
Routine  Missing  Sensitive / uncertain
draft    details  -> human review
     \    |     /
      \   |    /
       Ticket result + audit log
```

The LLM proposes an intent, sentiment, priority, summary, and reply draft. Deterministic workflow rules enforce escalation. The first version must not issue refunds, promise replacements, change orders, or send customer-facing messages without an approved human action.

## Repository layout

```text
workflows/n8n/       Importable n8n workflow exports
scripts/             API smoke test and webhook test client
examples/tickets/    Synthetic test tickets
docs/                Architecture, setup, safety notes
tests/               Local validation tests
.env.example         Environment-variable template
```

## Requirements

- n8n (self-hosted recommended for local development)
- OpenRouter API key
- Python 3.10+ for helper scripts
- An OpenRouter model available to your account

## Quick start

1. Clone this repository.
2. Copy `.env.example` to `.env` and add your OpenRouter key. Never commit `.env`.
3. In OpenRouter, check model availability and spending limits.
4. In n8n, create an HTTP Header Auth credential:
   - Header name: `Authorization`
   - Header value: `Bearer YOUR_OPENROUTER_API_KEY`
5. Import `workflows/n8n/customer_support_triage_openrouter.json`.
6. Attach the credential to the OpenRouter request node.
7. Activate or test the webhook and send one of the sample payloads.

See [n8n setup](docs/setup-n8n.md) and [architecture](docs/architecture.md).

## API smoke test

PowerShell:

```powershell
$env:OPENROUTER_API_KEY = Read-Host "OpenRouter API key"
python scripts/test_openrouter.py
```

Webhook test:

```powershell
python scripts/send_test_ticket.py --url "http://localhost:5678/webhook-test/pilgrim-ai-support" --ticket examples/tickets/order_status.json
```

Check the exact webhook path and payload schema in the imported workflow before using the command.

## Safety principles

- Treat customer messages and retrieved content as untrusted input.
- Do not expose secrets or internal prompts in responses.
- Escalate medical, allergy, adverse-reaction, safety, legal, chargeback, and other high-risk complaints.
- Do not invent order status, refund eligibility, shipping dates, or company policy.
- Require human approval before sending a reply or taking an account/order action.
- Minimize stored customer data; use synthetic data for demos.

More detail: [Safety and guardrails](docs/safety-and-guardrails.md).

## Development status

- [x] Repository scaffold and documentation
- [ ] Import workflow into n8n
- [ ] Configure OpenRouter credential
- [ ] Verify request/response schema against current OpenRouter model
- [ ] Test routine, refund, damaged-item, and safety-escalation cases
- [ ] Add approval notification channel
- [ ] Add persistent ticket store and analytics

## Disclaimer

This is an educational portfolio project, not an official Pilgrim system. Names and sample tickets are illustrative. Do not connect it to real customer accounts or production services without authorization and appropriate security review.
