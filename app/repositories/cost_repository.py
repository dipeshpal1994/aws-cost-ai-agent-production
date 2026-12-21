
from sqlalchemy.orm import Session

class CostRepository:
    def __init__(self, db: Session):
        self.db = db

    def save_cost(self, record):
        self.db.add(record)
        self.db.commit()
