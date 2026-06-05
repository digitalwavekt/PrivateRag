# VS Code Integration

Create a private API key from the dashboard or:

```http
POST /api/admin/api-keys
Authorization: Bearer <jwt>
Content-Type: application/json

{"name":"continue-vscode"}
```

## Continue

```json
{
  "models": [
    {
      "title": "DW Coder",
      "provider": "openai",
      "model": "dw-coder",
      "apiBase": "https://ai.yourdomain.com/v1",
      "apiKey": "dw_private_user_key"
    }
  ],
  "contextProviders": [
    { "name": "codebase" },
    { "name": "diff" },
    { "name": "terminal" }
  ]
}
```

## Cline/OpenAI-Compatible Clients

- Base URL: `https://ai.yourdomain.com/v1`
- API key: user-specific `dw_...` key
- Model: `dw-coder`

The backend accepts API keys through `X-API-Key` and bearer tokens. Keep keys per user so audit logs and rate limits remain meaningful.

