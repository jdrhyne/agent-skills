# Zendesk API reference

Use the authenticated tenant and the smallest endpoint that answers the request. With a local client, build a relative path under `/api/v2/`, URL-encode search parameters and send authentication only to that tenant over HTTPS.

| Operation | Method and path | Scope |
| --- | --- | --- |
| Verify identity | GET `/users/me.json` | Connection check |
| Search tickets | GET `/search.json` with a `query` parameter | Example filter `type:ticket status:open assignee:me` |
| Read one ticket | GET `/tickets/{ticket_id}.json` | Verify ticket ID and current status |
| Search users | GET `/users/search.json` | Resolve a specific requester or agent |
| Get tickets in a view | GET `/views/{view_id}/tickets.json` | Bounded queue reads |
| Read ticket metrics | GET `/tickets/{ticket_id}/metrics.json` | Metrics for one ticket |
| List requester tickets | GET `/users/{user_id}/tickets/requested.json` | Constrain by requester |
| Read organization tickets | GET `/organizations/{organization_id}/tickets.json` | Constrain by organization |
| List views, macros, or organizations | GET `/views.json`, `/macros.json`, or `/organizations.json` | Bound the listing to the task |
| Create a user | POST `/users.json` | Verify the intended identity, role and notification effects |
| Update several tickets | PUT `/tickets/update_many.json` | Review exact IDs and fields and check each job result |
| Create a ticket | POST `/tickets.json` | Review the subject, requester, comment and visibility first |
| Update a ticket | PUT `/tickets/{ticket_id}.json` | Confirm the intended fields and notification effects |

Place update fields under the `ticket` object. Use an explicit `comment.public` value when creating a comment. An internal note has `public: false`. Public replies, status changes and bulk updates require the corresponding user authorization. Read back the affected ticket after a change. [Zendesk Tickets API](https://developer.zendesk.com/api-reference/ticketing/tickets/tickets/)

Use cursor pagination when the endpoint supports it. Respect endpoint-specific limits, cap pages to the requested scope, and report partial results. Validate every next link against the exact tenant's HTTPS origin and expected endpoint before forwarding credentials. Disable automatic redirects for authenticated requests or validate each hop before resending credentials. [Zendesk pagination](https://developer.zendesk.com/api-reference/introduction/pagination/)
