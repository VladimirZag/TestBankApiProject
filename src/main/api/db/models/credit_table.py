from sqlalchemy import Column, Integer, String, ForeignKey, Float, DateTime

from src.main.api.db.base import Base
from src.main.api.db.models.account_table import Account


class Credit(Base):
    __tablename__ = "credit"
    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    account_id = Column(Integer, ForeignKey(Account.id), nullable=False)
    amount = Column(Float, nullable=False)
    term_months = Column(Integer, nullable=False)
    balance = Column(Float, nullable=False)
    created_at = Column(DateTime, nullable=False)
