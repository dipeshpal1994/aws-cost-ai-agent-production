# Enterprise Architecture Documentation

## Mermaid System Flow

``` mermaid
flowchart TD
    Scheduler --> Collector
    Collector --> Organizations
    Organizations --> AssumeRole
    AssumeRole --> CostExplorer
    CostExplorer --> Redis
    Redis --> PostgreSQL
    PostgreSQL --> LangGraph
    LangGraph --> OpenAI
    LangGraph --> Slack
    OpenAI --> Dashboard
```

## Mermaid Sequence Diagram

``` mermaid
sequenceDiagram
    participant Scheduler
    participant Collector
    participant AWS
    participant Graph
    participant OpenAI
    participant Slack

    Scheduler->>Collector: Trigger collection
    Collector->>AWS: Query Cost Explorer
    AWS-->>Collector: Cost data
    Collector->>Graph: Update state
    Graph->>OpenAI: Explain anomalies
    OpenAI-->>Graph: Recommendations
    Graph->>Slack: Send notification
```

## PlantUML Architecture

``` plantuml
@startuml
actor User
node FastAPI
node LangGraph
database PostgreSQL
queue Redis
cloud AWS
node OpenAI
node Slack

User --> FastAPI
FastAPI --> LangGraph
LangGraph --> PostgreSQL
LangGraph --> Redis
LangGraph --> AWS
LangGraph --> OpenAI
LangGraph --> Slack
@enduml
```

## PostgreSQL ER Diagram

``` text
daily_cost
-----------
id PK
account_id
service
amount
date

forecast
-----------
id PK
account_id
predicted_cost
forecast_date

anomaly
-----------
id PK
daily_cost_id FK
severity
description

recommendation
-----------
id PK
anomaly_id FK
recommendation_text
```

## C4 Context Diagram

``` text
[Engineering Team]
        |
        v
[AWS Cost Agent System]
  |      |      |
  v      v      v
AWS   OpenAI  Slack
```

## C4 Container Diagram

``` text
FastAPI API
   |
LangGraph Engine
   |
Repositories
   |
PostgreSQL + Redis
```
