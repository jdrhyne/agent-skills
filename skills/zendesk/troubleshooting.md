# Zendesk troubleshooting

| Symptom | What to check |
| --- | --- |
| 401 | Verify the tenant and selected credential mechanism privately. Reconnect the user through the secret manager or OAuth flow. |
| 403 | Check the authenticated identity, scopes and role for this operation. Surface missing access. |
| Empty search | Encode the query parameter. For a known ticket ID, read the ticket directly to avoid search indexing delay. |
| Update rejected | Read the current state and required fields. Determine whether the requested transition is available. Ask before creating a substitute ticket. |
| 429 | Honor the response's `Retry-After` interval. Bound retries for reads. For a write with an uncertain result, verify the target state before retrying. |
| Missing page | Inspect the endpoint's pagination method, the last successful page and whether the requested bound was hit. Treat partial results explicitly. |
| TLS error | Verify the tenant, certificate chain and system trust store before retrying. |

[Zendesk rate limits](https://developer.zendesk.com/api-reference/introduction/rate-limits/)
