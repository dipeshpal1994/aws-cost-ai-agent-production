# Production AWS Cost Agent: Detailed Project Documentation


## Included components:
- LangGraph DAG orchestration with conditional routing
- PostgreSQL repositories and services
- Redis caching
- APScheduler scheduling
- AWS Organizations multi-account support
- IAM AssumeRole support
- Slack and OpenAI integrations
- Alembic migrations
- Kubernetes and Helm manifests
- Terraform infrastructure
- Prometheus and Grafana monitoring
- Integration and load tests


## Folder Structure

### app/agents

Contains autonomous business agents.

-   collector_agent.py
    -   Retrieves cost data from AWS Cost Explorer.
-   anomaly_agent.py
    -   Detects cost spikes using thresholds or ML.
-   forecast_agent.py
    -   Predicts month-end spend.
-   budget_agent.py
    -   Compares actual vs allocated budgets.
-   recommendation_agent.py
    -   Generates optimization recommendations.
-   supervisor.py
    -   Coordinates agent execution.

### app/graph

Contains LangGraph orchestration.

Flowchart:

User Request ↓ Supervisor ├── Collector ├── Forecast ├── Anomaly ├──
Recommendation └── Notify

Conditional Routing: if anomaly=True → Slack Alert else → Persist only

### app/repositories

Database access layer.

### app/services

Business logic layer.

### app/cache

Redis caching implementation.

### app/aws

AWS integrations: - Organizations - Cost Explorer - STS AssumeRole

### app/integrations

External integrations: - OpenAI - Slack - Teams

### infra

Infrastructure definitions: - Terraform - Kubernetes - Helm

### monitoring

Observability stack: - Prometheus - Grafana

### tests

-   Unit tests
-   Integration tests
-   Load tests

## End-to-End Flowchart

APScheduler/EventBridge ↓ Collector Agent ↓ AWS Organizations ↓
AssumeRole into Accounts ↓ Cost Explorer Queries ↓ Redis Cache ↓
PostgreSQL Persistence ↓ LangGraph Routing ↓ OpenAI Analysis ↓
Slack/Teams Alerts ↓ Grafana Dashboards

## Security

-   IAM least privilege
-   Secret Manager integration
-   RBAC support

## Scalability

-   Horizontal API scaling
-   Redis caching
-   Async workers
-   Multi-account aggregation

## Design diagrams

These high-resolution PNG diagrams are designed for repository documentation, presentations and interview walkthroughs.

### System architecture

![Production AWS Cost AI Agent system architecture](../docs/diagrams/system-architecture.png)

### End-to-end request and data flow

![Production AWS Cost AI Agent request and data flow](../docs/diagrams/request-data-flow.png)

### Deployment and runtime topology

![Production AWS Cost AI Agent deployment topology](../docs/diagrams/deployment-topology.png)
