flowchart TD

A[User Request]

A --> B[Application]

B --> C[Runtime]

C --> D[Goal]

D --> E[Task]

E --> F[Intent Analysis]

F --> G[Context Resolution]

G --> H[Memory Engine]

H --> I[Planner]

I --> J[Execution Plan]

J --> K[Workflow Engine]

K --> L[Executor]

L --> M[Capability Resolver]

M --> N[Tool Registry]

N --> O[Tool]

O --> P[Observation]

P --> Q[Reflection Engine]

Q --> R{Need Replan?}

R -->|Yes| I

R -->|No| S{More Steps?}

S -->|Yes| L

S -->|No| T[Memory Engine]

T --> U[Result]

U --> V[Application]

V --> W[User Response]
