
from app.repositories.cost_repository import CostRepository

class CostService:
    def __init__(self, repo):
        self.repo = repo
