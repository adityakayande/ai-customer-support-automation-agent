# Safety and guardrails

This is an educational prototype, not an official Pilgrim system and not production-ready.

## Workflow controls
- Potential allergy, rash, hives, swelling, burning, irritation, breathing difficulty, injury, hospitalization, or other adverse-reaction language triggers urgent human review.
- Refunds, returns, damaged products, billing disputes, high priority, low confidence, and parsing failures require human review.
- Invalid model output fails closed to human review.
- The workflow always sets `send_to_customer` and `auto_send_enabled` to false.
- No email, WhatsApp, SMS, refund, order-change, or other customer-side-effect node is included.

## Data handling
- Use synthetic tickets in development and demonstrations.
- Do not send payment-card details, passwords, government identifiers, medical records, or unnecessary personal data to the model.
- Customer email is excluded from the model prompt.
- Ticket text is still sent to the selected OpenRouter model. Review provider data policies before using real support data.
- Restrict n8n access and protect webhook URLs.

## Human review
A support employee must verify customer identity, order facts, current policy, and the suggested response before taking action. The model is not an authority on order status, refund eligibility, product formulation, or medical safety.

## Prompt injection
Customer messages are untrusted input. Validate all model output, use deterministic routing, and do not let untrusted text select privileged tools or actions.