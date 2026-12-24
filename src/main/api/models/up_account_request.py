from src.main.api.models.base_model import BaseModel


class UpAccountRequest(BaseModel):
    accountId: int
    amount: float
