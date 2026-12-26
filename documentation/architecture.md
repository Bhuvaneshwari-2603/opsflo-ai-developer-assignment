# Architecture
## Task 1
```mermaid
flowchart LR
  A[Complaint] --> B[LLM or rules] --> C[Validation] --> D[Safety guard] --> E[(SQLite)] --> F[JSON]
```
## Task 5
```mermaid
flowchart LR
  A[Request] --> B{LLM needs a tool?}
  B -- no --> F[Reply]
  B -- yes --> C[Strict validation] --> D[Python function] --> E[LLM] --> F
  B --> L[(Log)]
  F --> L
```
