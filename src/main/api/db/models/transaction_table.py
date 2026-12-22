from sqlalchemy import Column, Integer, ForeignKey, Float, String, DateTime

from src.main.api.db.base import Base
from src.main.api.db.models.account_table import Account
from src.main.api.db.models.credit_table import Credit


class Transaction(Base):
    __tablename__ = "transaction"
    id = Column(Integer, primary_key=True, autoincrement=True, nullable=False)
    to_account_id = Column(Integer, ForeignKey(Account.id))
    from_account_id = Column(Integer, ForeignKey(Account.id))
    credit_id = Column(Integer, ForeignKey(Credit.id))
    amount = Column(Float, nullable=False)
    transaction_type = Column(String, nullable=False)
    created_at = Column(DateTime, nullable=False)
