from typing import List, Optional

from src.main.api.models.base_model import BaseModel


class GetTransactionsResponse(BaseModel):
    id: int
    number: str
    balance: float
    transactions: List[Transaction]


class Transaction(BaseModel):
    transactionId: int
    type: str
    amount: float
    fromAccountId: Optional[int] = None  # ← может быть null (deposit)
    toAccountId: Optional[int] = None
    createdAt: str
