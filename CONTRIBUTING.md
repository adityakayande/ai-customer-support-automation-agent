# Contributing

1. Create a branch for each feature or fix.
2. Keep API keys, credentials, customer data, and private webhook URLs out of commits.
3. Use synthetic test tickets.
4. Update tests and documentation when behavior changes.
5. Verify the n8n export is valid JSON and can be imported.
6. Preserve fail-closed behavior: uncertain or sensitive tickets require human review.
7. Do not add automatic customer messaging, refunds, or order changes without explicit authorization and an approval design.

## Local checks

```bash
python -m unittest discover -s tests -v
python -m py_compile scripts/test_openrouter.py scripts/send_test_ticket.py
```
