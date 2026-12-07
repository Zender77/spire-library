# spire-library
A codex using the slay the spire 2 API to look through cards and see what cards generally synergize well with others.


##issues
*Initial set up and configuration

Issue 1: Testing the single-card endpoint with lowercase `/api/cards/strike` returned a `404 Not Found` error.
 Solution: Queried `/api/cards` to inspect the raw JSON schema and discovered card IDs are uppercase (e.g., `ABRASIVE`), and querying the full list gives access to `keywords` and `powers_applied` fields for filtering.