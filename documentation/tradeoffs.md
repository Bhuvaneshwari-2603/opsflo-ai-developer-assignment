# Trade-offs
| Choice | Alternative | Reason |
|---|---|---|
| SQLite | PostgreSQL | No server needed |
| LLM with rule fallback | Rules only | Handles varied wording, still works offline |
| Direct OpenAI-compatible SDK | LangChain | Fewer layers, easy to explain, provider set by env |
| Extractive summary | LLM summary | Predictable and testable, but less fluent |
| One tool round | Agent loop | Enough for these requests |
