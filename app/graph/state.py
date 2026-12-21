
from typing import TypedDict
class CostState(TypedDict, total=False):
    account_id: str
    daily_cost: float
    anomaly_detected: bool
    explanation: str
