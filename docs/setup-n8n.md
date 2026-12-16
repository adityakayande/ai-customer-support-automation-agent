# n8n setup

## Prerequisites
- A running n8n instance.
- An OpenRouter API key with available credits.
- A model available to your OpenRouter account.

## Import
1. Open n8n and choose **Import from File**.
2. Select `workflows/n8n/customer_support_triage_openrouter.json`.
3. Open the **OpenRouter - Triage & Draft** HTTP Request node.

## Configure credentials
Create an n8n **Header Auth** credential:
- Name: `Authorization`
- Value: `Bearer YOUR_OPENROUTER_API_KEY`

Select the saved credential on the HTTP Request node. Never paste the key into Code nodes, workflow JSON, or Git.

## Test
1. Start the workflow's test webhook listener.
2. POST a sample JSON ticket to the test URL. The webhook path is `pilgrim-ai-support`.
3. Use the sample payloads under `examples/tickets/`.
4. Confirm the order-status ticket returns a draft and the product-safety ticket goes to urgent escalation.
5. Confirm `send_to_customer` and `auto_send_enabled` are both false.

## Troubleshooting
- 401: check the Header Auth credential and Bearer prefix.
- 402: check available credits and spending limits.
- 403: inspect key permissions and provider restrictions.
- 404: verify the model ID is available.
- 429: review rate limits or reduce test frequency.
- Invalid model output: the workflow should fail closed to human review.

Do not expose a production webhook publicly without authentication, rate limiting, and suitable access controls.