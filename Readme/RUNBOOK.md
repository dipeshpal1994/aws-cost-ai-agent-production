# AWS Cost Agent Production Runbook

## 1. Prerequisites

-   Docker 24+
-   Docker Compose
-   Python 3.12+
-   PostgreSQL 16
-   Redis 7
-   AWS IAM permissions:
    -   Cost Explorer
    -   Organizations
    -   STS AssumeRole
-   OpenAI API key
-   Slack Bot Token

## 2. Environment Variables

-   OPENAI_API_KEY
-   DATABASE_URL
-   REDIS_URL
-   AWS_REGION
-   SLACK_BOT_TOKEN
-   ROLE_ARNS

## 3. Local Startup Sequence

1.  Clone repository
2.  Create `.env`
3.  Run `docker compose up --build`
4.  Verify:
    -   FastAPI: localhost:8000/docs
    -   PostgreSQL: localhost:5432
    -   Redis: localhost:6379

## 4. Daily Workflow

Scheduler ↓ Collector Agent ↓ LangGraph Supervisor ↓ Anomaly Detection ↓
Forecasting ↓ LLM Explanation ↓ Persistence ↓ Slack Notification

## 5. Kubernetes Deployment

kubectl apply -f infra/k8s/

## 6. Troubleshooting

-   Cost Explorer AccessDenied → validate IAM permissions.
-   Empty costs → verify Cost Explorer activation.
-   Slack failures → verify bot scopes.
-   OpenAI failures → validate API key.

## 7. Disaster Recovery

-   Restore PostgreSQL backup.
-   Rebuild Redis cache.
-   Replay cost collection jobs.
