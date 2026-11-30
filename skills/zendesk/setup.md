# Connect Zendesk

Use an authenticated Zendesk integration for the intended tenant when available. For a local HTTP client, configure the tenant subdomain and OAuth access token through a secret manager or protected environment. Use `ZENDESK_SUBDOMAIN` and `ZENDESK_OAUTH_TOKEN` for the OAuth route.

For an existing single-tenant integration still using API-token authentication, `ZENDESK_EMAIL` and `ZENDESK_TOKEN` supply the legacy credentials. Zendesk documents API tokens as deprecated and requires global OAuth for integrations distributed to multiple customers. Follow the provider's migration instructions for that deployment. [Zendesk authentication](https://developer.zendesk.com/api-reference/introduction/security-and-auth/)

Check the tenant against the intended account. Construct an HTTPS origin from one validated account label and the literal suffix `.zendesk.com`. Keep authentication inside the client or connector. Do not put secrets into chat, shell argument lists, logs, examples or memory files.

Verify with one authenticated request to `GET /api/v2/users/me.json`. Check the HTTP status and account identity privately. Report connection status only. If access fails, ask the user to reconnect through the normal credential interface.
